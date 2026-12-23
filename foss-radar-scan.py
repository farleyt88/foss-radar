#!/usr/bin/env python3
"""Rebuild the FOSS Radar catalog from data/tools.json.

    python3 foss-radar-scan.py             rescore and regenerate the Markdown
    python3 foss-radar-scan.py --refresh   pull stars, last push, license and archive
                                           status from GitHub first
    python3 foss-radar-scan.py --check     validate data and generated files, change nothing

--refresh talks to the GitHub GraphQL API using GITHUB_TOKEN / GH_TOKEN if set,
otherwise the `gh` CLI if it's logged in.
"""

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent
TOOLS_DB = ROOT / "data" / "tools.json"
RETIRED_DB = ROOT / "data" / "retired.json"
SCAN_LOG = ROOT / "data" / "scan-history.json"
README = ROOT / "README.md"
CATALOG = ROOT / "CATALOG.md"
CATEGORIES_DIR = ROOT / "categories"
VENDORS_DIR = ROOT / "vendors"

TODAY = date.today()

# Vendors we actually run. Only these earn vendor points, and only when the
# project's own repo or docs show support (see `verified_vendors`).
TARGET_VENDORS = {"nokia": "Nokia", "ciena": "Ciena", "ribbon": "Ribbon",
                  "aviat": "Aviat", "sel": "SEL"}
VENDOR_ALIASES = {"sel icon": "sel", "sel-icon": "sel", "alcatel-lucent": "nokia"}

# Areas, in display order. Each tool lives in exactly one. The terms are only
# used to suggest an area for entries that don't have a valid one yet.
AREAS = [
    ("NETCONF, YANG & gNMI", "netconf-yang-gnmi",
     "Model-driven management: clients, libraries, YANG models and tooling.",
     {r"netconf": 3, r"yang": 3, r"restconf": 3, r"gnmi": 3, r"gnoi": 3, r"gribi": 3,
      r"openconfig": 2, r"pyang": 3, r"grpc": 1}),
    ("Telemetry & Monitoring", "telemetry-monitoring",
     "Collectors, exporters, time-series storage, flow and dashboards.",
     {r"telemetry": 3, r"monitor(ing)?": 2, r"prometheus": 3, r"grafana": 3, r"telegraf": 3,
      r"influx(db)?": 3, r"snmp": 2, r"netflow": 3, r"sflow": 3, r"ipfix": 3, r"flows?": 1,
      r"exporter": 2, r"metrics": 2, r"observability": 2, r"opentelemetry|otel": 2,
      r"latency": 1, r"ping": 1, r"uptime": 2, r"dashboards?": 1}),
    ("Logs, Alarms & Events", "logs-alarms-events",
     "Syslog, SNMP traps, alarm handling, event correlation and alert routing.",
     {r"syslog": 3, r"logs?": 2, r"logging": 2, r"alarms?": 3, r"alert(s|ing)?": 2,
      r"traps?": 3, r"event correlation": 4, r"incidents?": 2, r"on-call": 3, r"siem": 3}),
    ("Automation & Config Management", "automation",
     "Frameworks, device drivers and SDKs for pushing and pulling config.",
     {r"ansible": 3, r"nornir": 3, r"napalm": 3, r"netmiko": 3, r"scrapli": 3,
      r"automation": 2, r"automate": 1, r"sdk": 2, r"provisioning": 2, r"orchestrat\w*": 2,
      r"terraform": 2, r"salt(stack)?": 2, r"workflows?": 1, r"cli": 1, r"ssh": 1, r"api": 1}),
    ("Config Backup & Analysis", "config-backup-analysis",
     "Config backup, parsing, diffing, compliance and network modeling.",
     {r"rancid": 4, r"oxidized": 4, r"backups?": 3, r"batfish": 4, r"pars(e|er|ing)": 2,
      r"diff(s|ing)?": 1, r"compliance": 3, r"anonymi[sz]\w*": 3, r"acls?": 2,
      r"linting|linter": 2}),
    ("Inventory & Source of Truth", "inventory-source-of-truth",
     "NetBox and friends, IPAM, CMDB and circuit/asset tracking.",
     {r"netbox": 4, r"nautobot": 4, r"source of truth": 4, r"ipam": 4, r"inventory": 3,
      r"cmdb": 3, r"dcim": 3, r"assets?": 1, r"grist": 3, r"circuits?": 2}),
    ("Topology & Diagrams", "topology-diagrams",
     "Topology discovery, network maps, weathermaps and diagram tools.",
     {r"topology": 3, r"diagrams?": 3, r"maps?": 2, r"weathermap": 4, r"visuali[sz]\w*": 2,
      r"draw\.?io": 3, r"lldp": 2, r"discovery": 1}),
    ("Routing, TE & Planning", "routing-te-planning",
     "Routing stacks, BGP and PCE tooling, RPKI, looking glasses and optical planning.",
     {r"bgp": 3, r"ospf": 3, r"is-is|isis": 3, r"pcep?": 3, r"rpki": 4, r"looking glass": 4,
      r"route servers?": 4, r"bmp": 3, r"bgp-ls": 4, r"segment routing|sr-te|srv6": 2,
      r"traffic engineering": 3, r"path computation": 4, r"routing (daemon|suite|stack)": 4,
      r"gnpy": 4, r"(optical|network) planning": 3}),
    ("Labs, Emulation & Testing", "labs-testing",
     "Containerlab and other emulators, simulators, traffic generators and test frameworks.",
     {r"containerlab": 4, r"emulat\w*": 3, r"simulat\w*": 3, r"labs?": 2, r"gns3": 4,
      r"eve-ng": 4, r"mininet": 4, r"testbed": 3, r"traffic generator": 4, r"testing": 2,
      r"tests?": 1, r"pytest": 2, r"benchmark\w*": 2, r"iperf": 3, r"fuzz\w*": 2}),
    ("Timing & Sync", "timing-sync",
     "PTP, NTP and synchronization.",
     {r"ptp": 4, r"ntp": 4, r"ieee 1588|1588": 4, r"synce": 4, r"chrony": 4,
      r"precision time": 4, r"time sync\w*": 4, r"timing": 2}),
    ("Utility & OT Protocols", "utility-ot",
     "Substation and SCADA protocols: IEC 61850, DNP3, IEC 60870, SEL tooling.",
     {r"iec ?61850": 5, r"dnp3": 5, r"iec ?60870\S*": 5, r"scada": 4, r"substations?": 4,
      r"goose": 3, r"modbus": 4, r"ics": 2, r"ot": 2, r"schweitzer": 4,
      r"protection relays?": 4, r"smart grid": 3}),
    ("AI & MCP Tools", "ai-mcp",
     "MCP servers and AI assistants aimed at network operations.",
     {r"mcp": 5, r"model context protocol": 5, r"llms?": 3, r"ai agents?": 3, r"agentic": 3,
      r"claude": 3, r"chatgpt|openai": 2, r"copilot": 2}),
    ("Platform & Self-Hosted", "platform-self-hosted",
     "General infrastructure the rest runs on: databases, containers, CI and self-hosted apps.",
     {r"databases?": 2, r"kubernetes|k8s": 2, r"docker": 1, r"self-hosted": 2,
      r"ci/cd|ci": 1, r"git": 1, r"wiki": 2, r"notes?": 1, r"terminal": 1}),
]
AREA_NAMES = [a[0] for a in AREAS]
AREA_SLUGS = {a[0]: a[1] for a in AREAS}
AREA_BLURBS = {a[0]: a[2] for a in AREAS}
FALLBACK_AREA = "Platform & Self-Hosted"

# What the focus score rewards. A tool gets the weight of its strongest group,
# plus a small bonus if it touches more than one, so a long description that
# mentions everything can't outrank a tool that does one important job well.
FOCUS_GROUPS = [
    ("model-driven management", 25,
     r"netconf|yang|restconf|gnmi|gnoi|gribi|openconfig|pyang"),
    ("transport and packet-optical", 25,
     r"mpls|sr-mpls|segment routing|srv6|rsvp(-te)?|evpn|vpws|vpls|l2vpn|carrier ethernet|"
     r"metro ethernet|optical|dwdm|otn|roadm|coherent|microwave|transport networks?|backhaul|"
     r"is-is|isis|bgp-ls|pcep?|traffic engineering|y\.1731|twamp|cfm|oam"),
    ("utility, OT and timing", 25,
     r"iec ?61850|dnp3|iec ?60870\S*|scada|substations?|goose|modbus|ptp|ieee 1588|synce|"
     r"ntp|timing|protection relays?"),
    ("telemetry and monitoring", 20,
     r"telemetry|snmp|netflow|sflow|ipfix|syslog|prometheus|grafana|telegraf|influxdb|"
     r"opentelemetry|monitoring|observability|exporter|time[- ]series|metrics|traceroute|"
     r"otdr|fib(er|re)|pcaps?|packet captures?|wireshark"),
    ("network automation", 20,
     r"ansible|nornir|napalm|netmiko|scrapli|network automation|netdevops|provisioning|"
     r"config(uration)? (backups?|management|compliance|parsers?)|oxidized|rancid|batfish|"
     r"containerlab|network devices?|network config(uration)?s?|show commands?|cli output|"
     r"textfsm|ntc-templates|ttp|pyats|genie|acls?"),
    ("alarms, logs and events", 20,
     r"alarms?|fault management|snmp traps?|event correlation|alertmanager|alerting|on-call|"
     r"logs?|logging"),
    ("routing", 15,
     r"bgp|ospf|rpki|bmp|looking glass|route servers?|routing"),
    ("labs and emulation", 15,
     r"emulat\w*|simulat\w*|virtual routers?|network labs?|traffic generators?|gns3|eve-ng|"
     r"mininet|network tests?|network testing"),
    ("inventory and topology", 15,
     r"netbox|nautobot|source of truth|ipam|inventory|topology|grist|lldp|diagrams?"),
    ("mentions a target vendor", 10,
     r"nokia|sr ?os|sros|sr ?linux|srlinux|nsp|ciena|saos|waveserver|ribbon|aviat|schweitzer"),
]
FOCUS_BREADTH_BONUS = 5
FOCUS_CAP = 30
COMPILED_FOCUS = [(n, w, re.compile(rf"\b(?:{p})\b", re.I)) for n, w, p in FOCUS_GROUPS]
COMPILED_AREAS = [(name, [(re.compile(rf"\b(?:{t})\b", re.I), w) for t, w in terms.items()])
                  for name, _, _, terms in AREAS]

REQUIRED_FIELDS = ("name", "url", "description", "category")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MISSING_GRACE_DAYS = 14
TOP_N = 25
VENDOR_PREVIEW = 10


# --------------------------------------------------------------------------- io

def load_json(path, default):
    if not path.exists():
        return default
    with open(path) as handle:
        return json.load(handle)


def atomic_write(path, content):
    """Write text atomically so an interrupted run can't leave a half-written file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = path.stat().st_mode & 0o777 if path.exists() else 0o644
    with tempfile.NamedTemporaryFile("w", dir=path.parent, prefix=f".{path.name}.",
                                     delete=False) as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
        temp_path = Path(handle.name)
    temp_path.chmod(mode)
    temp_path.replace(path)


def write_json(path, data):
    atomic_write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------- helpers

def normalize_url(url):
    value = (url or "").strip().rstrip("/")
    parts = urlsplit(value)
    scheme = "https" if parts.scheme.lower() in {"http", "https"} else parts.scheme.lower()
    host = parts.netloc.lower()
    path = parts.path.rstrip("/")
    if host in {"github.com", "www.github.com"}:
        host = "github.com"
        path = path.removesuffix(".git").lower()
    return urlunsplit((scheme, host, path, parts.query, parts.fragment))


def github_slug(url):
    match = re.match(r"https?://(?:www\.)?github\.com/([^/]+)/([^/#?]+)", (url or "").strip())
    if not match:
        return None
    return match.group(1), match.group(2).removesuffix(".git")


def canonical_vendor(name):
    key = VENDOR_ALIASES.get(name.strip().lower(), name.strip().lower())
    return TARGET_VENDORS.get(key, name.strip())


def tool_text(tool):
    return " ".join([tool.get("name", ""), tool.get("description", ""),
                     " ".join(tool.get("topics", []))])


def parse_date(value):
    try:
        return datetime.strptime(str(value)[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


def md(value):
    """Keep table cells on one line and free of pipes."""
    return " ".join(str(value or "").split()).replace("|", "/")


def short_description(text, limit=120):
    """First sentence of the description, trimmed for tables."""
    text = md(text).replace(" — ", ": ", 1).replace(" — ", ", ")
    match = re.match(r"(.+?[.!?])(\s|$)", text)
    if match and len(match.group(1)) >= 25:
        text = match.group(1)
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "..."
    return text


def fmt_stars(stars):
    stars = stars or 0
    if stars >= 1000:
        return f"{stars / 1000:.1f}k".replace(".0k", "k")
    return str(stars) if stars else "-"


def fmt_month(value):
    parsed = parse_date(value)
    return parsed.strftime("%b %Y") if parsed else "-"


def suggest_area(tool):
    text = tool_text(tool)
    best, best_score = FALLBACK_AREA, 0
    for name, terms in COMPILED_AREAS:
        score = sum(weight for pattern, weight in terms if pattern.search(text))
        if score > best_score:
            best, best_score = name, score
    return best


# ------------------------------------------------------------------- normalize

def normalize_tool(tool):
    """Bring one record up to the current schema without losing information."""
    tool["vendors"] = sorted({canonical_vendor(v) for v in tool.get("vendors", []) if v.strip()})
    verified = tool.get("verified_vendors")
    if verified is None:
        # Older records used one flag for the whole vendor list.
        verified = tool["vendors"] if tool.get("vendor_verified") else []
    verified = sorted({canonical_vendor(v) for v in verified}
                      & set(TARGET_VENDORS.values()) & set(tool["vendors"]))
    tool["verified_vendors"] = verified
    tool["vendor_verified"] = bool(verified)
    if tool.get("category") not in AREA_NAMES:
        tool["category"] = suggest_area(tool)
    for stale in ("score", "verified", "tags", "added"):
        tool.pop(stale, None)
    return tool


def deduplicate(tools):
    """Drop repeats by URL, then by name. The first record wins."""
    seen_urls, seen_names, kept, dropped = set(), set(), [], []
    for tool in tools:
        url = normalize_url(tool.get("url"))
        name = tool.get("name", "").casefold().strip()
        if url in seen_urls or name in seen_names:
            dropped.append(tool)
            continue
        seen_urls.add(url)
        seen_names.add(name)
        kept.append(tool)
    return kept, dropped


# ---------------------------------------------------------------------- scoring

def score_breakdown(tool):
    """Vendor fit (0-30) + network focus (0-30) + project health (0-40)."""
    verified = len(tool.get("verified_vendors", []))
    vendor = 0 if verified == 0 else 20 if verified == 1 else 30

    text = tool_text(tool)
    matched = [w for _, w, pattern in COMPILED_FOCUS if pattern.search(text)]
    focus = 0
    if matched:
        focus = max(matched) + (FOCUS_BREADTH_BONUS if len(matched) > 1 else 0)
    focus = min(FOCUS_CAP, focus)

    stars = tool.get("stars") or 0
    health = min(20, round(5 * math.log10(stars + 1)))
    pushed = parse_date(tool.get("updated", ""))
    if pushed:
        age = (TODAY - pushed).days
        health += 12 if age <= 183 else 8 if age <= 365 else 4 if age <= 730 else 0
    license_id = tool.get("license")
    if license_id == "NOASSERTION":
        health += 3
    elif license_id:
        health += 5
    if not tool.get("fork"):
        health += 3
    return {"vendor": vendor, "focus": focus, "health": min(40, health)}


def calculate_score(tool):
    return sum(score_breakdown(tool).values())


# ---------------------------------------------------------------------- refresh

REPO_FIELDS = ("nameWithOwner url stargazerCount pushedAt isArchived isFork "
               "licenseInfo { spdxId }")


def github_graphql(query):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        request = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": query}).encode(),
            headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)
    if shutil.which("gh"):
        result = subprocess.run(["gh", "api", "graphql", "-f", f"query={query}"],
                                capture_output=True, text=True, timeout=120)
        if result.stdout.strip():
            return json.loads(result.stdout)
        raise RuntimeError(f"gh api graphql failed: {result.stderr.strip()}")
    raise RuntimeError("no GitHub credentials: set GITHUB_TOKEN or log in with `gh auth login`")


def retire(tool, reason):
    return {"name": tool.get("name"), "url": tool.get("url"), "category": tool.get("category"),
            "reason": reason, "retired": TODAY.isoformat()}


def refresh_from_github(tools, retired):
    """Update repo stats in place. Returns (kept_tools, newly_retired, notes)."""
    targets = [(i, github_slug(t["url"])) for i, t in enumerate(tools) if github_slug(t["url"])]
    live = {}
    for start in range(0, len(targets), 50):
        chunk = targets[start:start + 50]
        query = "query {" + " ".join(
            f"r{i}: repository(owner: {json.dumps(o)}, name: {json.dumps(n)}) {{ {REPO_FIELDS} }}"
            for i, (o, n) in chunk) + "}"
        reply = github_graphql(query)
        for key, value in (reply.get("data") or {}).items():
            live[int(key[1:])] = value
        for error in reply.get("errors") or []:
            path = (error.get("path") or [""])[0]
            if path.startswith("r") and error.get("type") == "NOT_FOUND":
                live[int(path[1:])] = None
            elif path.startswith("r"):
                raise RuntimeError(f"GitHub error for {path}: {error.get('message')}")

    kept, newly_retired, notes = [], [], []
    today = TODAY.isoformat()
    for i, tool in enumerate(tools):
        if i not in live:
            kept.append(tool)
            continue
        repo = live[i]
        if repo is None:
            first_missing = parse_date(tool.setdefault("missing_since", today))
            if first_missing and (TODAY - first_missing).days >= MISSING_GRACE_DAYS:
                newly_retired.append(retire(tool, "repository no longer exists"))
            else:
                notes.append(f"not found on GitHub (retires after {MISSING_GRACE_DAYS} days): "
                             f"{tool['name']} {tool['url']}")
                kept.append(tool)
            continue
        tool.pop("missing_since", None)
        if repo["isArchived"]:
            newly_retired.append(retire(tool, "archived on GitHub"))
            continue
        new_url = repo["url"]
        if normalize_url(new_url) != normalize_url(tool["url"]):
            if github_slug(new_url)[1].lower() == github_slug(tool["url"])[1].lower():
                notes.append(f"moved: {tool['name']} {tool['url']} -> {new_url}")
                tool["url"] = new_url
            else:
                notes.append(f"REVIEW redirect: {tool['name']} {tool['url']} -> {new_url}")
        tool["stars"] = repo["stargazerCount"]
        if repo["pushedAt"]:
            tool["updated"] = repo["pushedAt"][:10]
        tool["license"] = (repo.get("licenseInfo") or {}).get("spdxId")
        tool["fork"] = repo["isFork"]
        tool["last_checked"] = today
        kept.append(tool)
    retired.extend(newly_retired)
    return kept, newly_retired, notes


# -------------------------------------------------------------------- rendering

def tool_link(tool):
    return f"[{md(tool['name'])}]({tool['url']})"


def vendor_cell(tool):
    return ", ".join(tool.get("verified_vendors", [])) or "-"


def ranked(tools):
    return sorted(tools, key=lambda t: (-t.get("relevance_score", 0), t["name"].casefold()))


def render_top(tools):
    rows = ["| # | Tool | Score | Area | Verified for | Stars | What it does |",
            "|--:|------|------:|------|--------------|------:|--------------|"]
    for rank, tool in enumerate(ranked(tools)[:TOP_N], 1):
        rows.append(f"| {rank} | {tool_link(tool)} | {tool['relevance_score']} | "
                    f"{tool['category']} | {vendor_cell(tool)} | {fmt_stars(tool.get('stars'))} | "
                    f"{short_description(tool['description'], 100)} |")
    return "\n".join(rows)


def render_staples(tools):
    """Hand-picked widely used projects (`"staple": true`), grouped by area."""
    staples = [t for t in tools if t.get("staple")]
    staples.sort(key=lambda t: (AREA_NAMES.index(t["category"]), -(t.get("stars") or 0)))
    rows = ["| Tool | Area | Stars | What it does |", "|------|------|------:|--------------|"]
    for tool in staples:
        rows.append(f"| {tool_link(tool)} | {tool['category']} | {fmt_stars(tool.get('stars'))} | "
                    f"{short_description(tool['description'], 100)} |")
    return "\n".join(rows)


def render_area_index(tools, prefix="categories/"):
    counts = Counter(t["category"] for t in tools)
    rows = ["| Area | Tools | Covers |", "|------|------:|--------|"]
    for name in AREA_NAMES:
        if counts[name]:
            rows.append(f"| [{name}]({prefix}{AREA_SLUGS[name]}.md) | {counts[name]} | "
                        f"{AREA_BLURBS[name]} |")
    return "\n".join(rows)


def render_vendor_preview(tools):
    blocks = []
    for vendor in TARGET_VENDORS.values():
        matches = [t for t in ranked(tools) if vendor in t.get("verified_vendors", [])]
        if not matches:
            continue
        shown = f", top {VENDOR_PREVIEW} shown" if len(matches) > VENDOR_PREVIEW else ""
        rows = [f"### {vendor}", "",
                f"{len(matches)} verified{shown}. [Full page](vendors/{vendor.lower()}.md)", "",
                "| Tool | Score | Area | What it does |", "|------|------:|------|--------------|"]
        for tool in matches[:VENDOR_PREVIEW]:
            rows.append(f"| {tool_link(tool)} | {tool['relevance_score']} | {tool['category']} | "
                        f"{short_description(tool['description'], 90)} |")
        blocks.append("\n".join(rows))
    return "\n\n".join(blocks)


def tool_table(tools, show_area=False):
    head = "| Score | Tool |" + (" Area |" if show_area else "") + \
           " Verified for | Stars | Last push | What it does |"
    sep = "|------:|------|" + ("------|" if show_area else "") + \
          "--------------|------:|-----------|--------------|"
    rows = [head, sep]
    for tool in ranked(tools):
        area = f" {tool['category']} |" if show_area else ""
        rows.append(f"| {tool['relevance_score']} | {tool_link(tool)} |{area} "
                    f"{vendor_cell(tool)} | {fmt_stars(tool.get('stars'))} | "
                    f"{fmt_month(tool.get('updated'))} | {short_description(tool['description'])} |")
    return "\n".join(rows)


def replace_block(text, name, body):
    pattern = re.compile(rf"(<!-- radar:{name} -->)(.*?)(<!-- /radar:{name} -->)", re.S)
    if not pattern.search(text):
        raise ValueError(f"README is missing the <!-- radar:{name} --> markers")
    replacement = body if name == "count" else f"\n{body}\n"
    return pattern.sub(lambda m: m.group(1) + replacement + m.group(3), text)


def render_readme(tools, current):
    text = replace_block(current, "count", str(len(tools)))
    text = replace_block(text, "top", render_top(tools))
    text = replace_block(text, "staples", render_staples(tools))
    text = replace_block(text, "areas", render_area_index(tools))
    return replace_block(text, "vendors", render_vendor_preview(tools))


def render_catalog(tools):
    by_area = {}
    for tool in tools:
        by_area.setdefault(tool["category"], []).append(tool)
    parts = [
        "# FOSS Radar: full catalog", "",
        f"All {len(tools)} tools, grouped by area and sorted by score. This file is generated "
        "by `foss-radar-scan.py`, so make changes in `data/tools.json` instead.", "",
        "[Back to the README](README.md)", "",
        render_area_index(tools)]
    for name in AREA_NAMES:
        if name in by_area:
            parts += ["", f"## {name}", "", AREA_BLURBS[name], "", tool_table(by_area[name])]
    return "\n".join(parts) + "\n"


def render_area_page(name, tools):
    return "\n".join([
        f"# {name}", "",
        f"{AREA_BLURBS[name]} {len(tools)} tools, highest score first.", "",
        "[Back to the README](../README.md) · [Full catalog](../CATALOG.md)", "",
        tool_table(tools), ""])


def render_vendor_page(vendor, tools, mentioned):
    lines = [
        f"# {vendor}", "",
        f"Tools whose own repo or docs show support for {vendor} gear. "
        f"{len(tools)} so far, highest score first.", "",
        "[Back to the README](../README.md)", "",
        tool_table(tools, show_area=True)]
    if mentioned:
        lines += ["", "## Mentioned but not verified", "",
                  f"These mention {vendor}, but I haven't found proof of support in the project "
                  "itself yet, so they don't get vendor points.", "",
                  tool_table(mentioned, show_area=True)]
    return "\n".join(lines) + "\n"


def generated_files(tools):
    """Everything the scanner owns, as {path: content}."""
    files = {CATALOG: render_catalog(tools)}
    by_area = {}
    for tool in tools:
        by_area.setdefault(tool["category"], []).append(tool)
    for name, items in by_area.items():
        files[CATEGORIES_DIR / f"{AREA_SLUGS[name]}.md"] = render_area_page(name, items)
    for vendor in TARGET_VENDORS.values():
        verified = [t for t in tools if vendor in t.get("verified_vendors", [])]
        mentioned = [t for t in tools
                     if vendor in t.get("vendors", []) and vendor not in t.get("verified_vendors", [])]
        if verified:
            files[VENDORS_DIR / f"{vendor.lower()}.md"] = render_vendor_page(
                vendor, verified, mentioned)
    files[README] = render_readme(tools, README.read_text())
    return files


def write_generated(tools):
    files = generated_files(tools)
    for path, content in files.items():
        if not path.exists() or path.read_text() != content:
            atomic_write(path, content)
    for folder in (CATEGORIES_DIR, VENDORS_DIR):
        for old in folder.glob("*.md"):
            if old not in files:
                old.unlink()
    return files


def write_second_brain(path, tools):
    front = (f'---\ntitle: "FOSS Radar"\ncategory: "Reference"\n'
             f'tags: ["foss", "tools", "automation", "network"]\ncreated: "02-03-2026"\n'
             f'updated: "{TODAY.strftime("%m-%d-%Y")}"\n---\n\n')
    atomic_write(Path(path).expanduser(), front + render_catalog(tools))


# ------------------------------------------------------------------------ check

def check(tools, retired):
    if not isinstance(tools, list) or not tools:
        return ["data/tools.json must be a non-empty list"]
    problems = []
    seen_urls, seen_names = {}, {}
    for tool in tools:
        label = tool.get("name") or tool.get("url") or "<unnamed>"
        for field in REQUIRED_FIELDS:
            if not str(tool.get(field, "")).strip():
                problems.append(f"{label}: missing {field}")
        if not str(tool.get("url", "")).startswith("https://"):
            problems.append(f"{label}: url must start with https://")
        if tool.get("category") not in AREA_NAMES:
            problems.append(f"{label}: unknown category {tool.get('category')!r}")
        url, name = normalize_url(tool.get("url")), str(tool.get("name", "")).casefold().strip()
        if url in seen_urls:
            problems.append(f"{label}: duplicate url (also {seen_urls[url]})")
        if name in seen_names:
            problems.append(f"{label}: duplicate name")
        seen_urls[url], seen_names[name] = label, label
        verified = tool.get("verified_vendors")
        if verified is None:
            problems.append(f"{label}: missing verified_vendors")
        elif not set(verified) <= set(tool.get("vendors", [])) & set(TARGET_VENDORS.values()):
            problems.append(f"{label}: verified_vendors must be target vendors listed in vendors")
        elif tool.get("vendor_verified") != bool(verified):
            problems.append(f"{label}: vendor_verified doesn't match verified_vendors")
        if not isinstance(tool.get("relevance_score"), int):
            problems.append(f"{label}: missing relevance_score (run the scanner)")
        for field in ("updated", "discovered", "last_checked"):
            if tool.get(field) and not DATE_RE.match(str(tool[field])):
                problems.append(f"{label}: {field} should be YYYY-MM-DD")
    retired_urls = {normalize_url(r.get("url")) for r in retired}
    for url, label in seen_urls.items():
        if url in retired_urls:
            problems.append(f"{label}: also listed in data/retired.json")
    if problems:
        return problems
    try:
        for path, content in generated_files(tools).items():
            if not path.exists():
                problems.append(f"{path.relative_to(ROOT)} is missing")
            elif path.read_text() != content:
                problems.append(f"{path.relative_to(ROOT)} is out of date (run the scanner)")
    except ValueError as error:
        problems.append(str(error))
    return problems


# ------------------------------------------------------------------------- main

def log_scan(entry):
    history = load_json(SCAN_LOG, [])
    history.append(entry)
    write_json(SCAN_LOG, history[-100:])


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--refresh", action="store_true",
                        help="update stars, last push, license and archive status from GitHub")
    parser.add_argument("--check", action="store_true",
                        help="validate data and generated files without changing anything")
    parser.add_argument("--second-brain", metavar="PATH",
                        help="also write the catalog with front matter to PATH")
    args = parser.parse_args()

    tools = load_json(TOOLS_DB, [])
    retired = load_json(RETIRED_DB, [])

    if args.check:
        problems = check(tools, retired)
        for problem in problems:
            print(f"FAIL {problem}")
        print(f"{len(tools)} tools, {len(retired)} retired: "
              f"{'OK' if not problems else f'{len(problems)} problem(s)'}")
        return 1 if problems else 0

    tools = [normalize_tool(t) for t in tools]
    tools, dropped = deduplicate(tools)
    for tool in dropped:
        print(f"  duplicate dropped: {tool['name']} {tool['url']}")

    newly_retired, notes = [], []
    if args.refresh:
        tools, newly_retired, notes = refresh_from_github(tools, retired)
        for tool in newly_retired:
            print(f"  retired ({tool['reason']}): {tool['name']} {tool['url']}")
        for note in notes:
            print(f"  {note}")

    changed = 0
    for tool in tools:
        score = calculate_score(tool)
        if tool.get("relevance_score") != score:
            tool["relevance_score"] = score
            changed += 1

    tools = ranked(tools)
    write_json(TOOLS_DB, tools)
    if newly_retired or not RETIRED_DB.exists():
        write_json(RETIRED_DB, retired)
    write_generated(tools)
    if args.second_brain:
        write_second_brain(args.second_brain, tools)

    log_scan({"timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
              "total": len(tools), "rescored": changed, "deduped": len(dropped),
              "refreshed": bool(args.refresh), "retired": len(newly_retired)})

    print(f"{len(tools)} tools, {changed} rescored, {len(newly_retired)} retired, "
          f"{len(dropped)} duplicates dropped")
    for rank, tool in enumerate(tools[:10], 1):
        print(f"  {rank:>2}. {tool['relevance_score']:>3} {tool['name']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
