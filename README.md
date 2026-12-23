# FOSS Radar

Open source tools for running a utility telecom transport network, ranked for the gear I work with: Nokia (SR OS, SR Linux, NSP), Ciena SAOS, Ribbon, Aviat microwave and SEL ICON.

It tracks <!-- radar:count -->632<!-- /radar:count --> tools right now. Stars, last push dates and archive status are refreshed from GitHub every week.

## Why I keep this

We're in the middle of moving a large utility network off legacy Ciena carrier ethernet and onto Nokia and Ribbon. Most network automation lists are written with data center and enterprise networks in mind, so the things that matter for transport (MPLS, optical, timing, substation comms, NMS northbound APIs) get buried. This is my running list of what's out there, scored so the tools that fit our kind of network end up near the top.

If you're on my team, start with the top 25, then check the vendor list for whatever platform you're working on.

## Top 25

<!-- radar:top -->
| # | Tool | Score | Area | Verified for | Stars | What it does |
|--:|------|------:|------|--------------|------:|--------------|
| 1 | [NetBox DeviceType Library](https://github.com/netbox-community/devicetype-library) | 86 | Inventory & Source of Truth | Ciena, Nokia | 1.7k | Community-sourced device type definitions for NetBox. |
| 2 | [ncclient](https://github.com/ncclient/ncclient) | 84 | NETCONF, YANG & gNMI | Nokia | 748 | Python library for NETCONF clients. |
| 3 | [gnmic](https://github.com/openconfig/gnmic) | 83 | NETCONF, YANG & gNMI | Nokia | 333 | gNMI CLI client and collector. |
| 4 | [NetGauze](https://github.com/NetGauze/NetGauze) | 79 | Telemetry & Monitoring | Nokia | 73 | High-performance Rust libraries and daemons for network protocol parsing and telemetry collection. |
| 5 | [OpenConfig Feature Profiles](https://github.com/openconfig/featureprofiles) | 79 | NETCONF, YANG & gNMI | Nokia | 73 | OpenConfig path definitions and Ondatra test suites for validating network device behavior. |
| 6 | [Nokia 7x50 YANG Models](https://github.com/nokia-steward/7x50_YangModels) | 78 | NETCONF, YANG & gNMI | Nokia | 79 | Official Nokia SR OS YANG models for configuration and management of 7x50 series routers (7750 SR... |
| 7 | [vscode-netconf](https://github.com/nokia-steward/vscode-netconf) | 78 | NETCONF, YANG & gNMI | Nokia | 34 | Nokia's official NETCONF client extension for Visual Studio Code. |
| 8 | [MDT Dialout Collector](https://github.com/network-analytics/mdt-dialout-collector) | 77 | NETCONF, YANG & gNMI | Nokia | 30 | Multi-vendor Model-Driven Telemetry (MDT) collector using gRPC dialout mode. |
| 9 | [Nokia SR Linux YANG Models](https://github.com/nokia-steward/srlinux-yang-models) | 77 | NETCONF, YANG & gNMI | Nokia | 20 | Official Nokia SR Linux YANG model repository. |
| 10 | [notconf](https://github.com/notconf/notconf) | 77 | NETCONF, YANG & gNMI | Nokia | 26 | NETCONF/RESTCONF device simulator based on Netopeer2. |
| 11 | [pySROS](https://github.com/nokia-steward/pysros) | 77 | NETCONF, YANG & gNMI | Nokia | 57 | Python 3 library for Nokia Service Router Operating System (SR OS). |
| 12 | [Nokia SR Linux Ansible Collection](https://github.com/nokia-steward/srlinux-ansible-integration) | 76 | Automation & Config Management | Nokia | 12 | Official Nokia Ansible collection for SR Linux device management. |
| 13 | [Nokia SROS Ansible Collection](https://github.com/nokia-steward/sros-ansible-integration) | 76 | Automation & Config Management | Nokia | 18 | Official Nokia Ansible collection for SR OS routers. |
| 14 | [twampy](https://github.com/nokia-steward/twampy) | 76 | Automation & Config Management | Nokia | 111 | Official Nokia Python implementation of TWAMP (RFC 5357) and STAMP (RFC 8762, 8972) for active... |
| 15 | [NAPALM SR Linux](https://github.com/napalm-automation-community/napalm-srlinux) | 75 | Automation & Config Management | Nokia | 10 | Community NAPALM driver for Nokia SR Linux OS. |
| 16 | [nl6](https://github.com/labmonkeys-space/nl6) | 75 | Telemetry & Monitoring | Ciena | 7 | Scalable network simulator for SNMP, SSH, REST, NetFlow v5/v9, IPFIX, sFlow, syslog, and gNMI... |
| 17 | [nokia-netconf-examples](https://github.com/nokia-steward/netconf-examples) | 75 | Automation & Config Management | Nokia | 7 | Official Nokia NETCONF example scripts and code samples. |
| 18 | [nokia-sr-skills](https://github.com/antoinekh/nokia-sr-skills) | 75 | AI & MCP Tools | Nokia | 10 | Claude Code skill plugin for inspecting and operating Nokia SR OS and SR Linux, including... |
| 19 | [pydantify](https://github.com/pydantify/pydantify) | 75 | NETCONF, YANG & gNMI | Nokia | 100 | CLI tool that transforms YANG models into Pydantic datastructures, serializable as RESTCONF... |
| 20 | [rconfig-sim](https://github.com/rconfig/rconfig-sim) | 75 | Labs, Emulation & Testing | Ciena | 10 | High-density network device simulator for load-testing NMS and configuration collection at scale... |
| 21 | [SR Linux Container Image](https://github.com/nokia/srlinux-container-image) | 75 | Labs, Emulation & Testing | Nokia | 104 | Official Nokia repository for the freely distributed SR Linux container image. |
| 22 | [vscode-sr](https://github.com/srl-labs/vscode-sr) | 75 | NETCONF, YANG & gNMI | Nokia | 11 | VS Code extension for Nokia SR OS and SR Linux configuration files. |
| 23 | [yang2sdk](https://github.com/ConsortiumGARR/yang2sdk) | 74 | NETCONF, YANG & gNMI | Nokia | 6 | Generates versioned Pydantic v2 SDKs directly from device YANG modules, including RESTCONF and... |
| 24 | [EDA Telemetry Lab](https://github.com/eda-labs/eda-telemetry-lab) | 73 | Telemetry & Monitoring | Nokia | 32 | Reference lab showing modern telemetry architecture for Nokia EDA + SR Linux data center fabrics. |
| 25 | [fcling](https://github.com/srl-labs/fcling) | 73 | Telemetry & Monitoring | Nokia | 3 | Async gNMI CLI and streaming observability engine for Nokia SR Linux fabrics. |
<!-- /radar:top -->

Everything else is in [CATALOG.md](CATALOG.md), or browse by area below.

## The big ones

The top 25 leans toward vendor-specific tools, so the big general-purpose projects end up further down the list. These are the ones I'd look at first for each job:

<!-- radar:staples -->
| Tool | Area | Stars | What it does |
|------|------|------:|--------------|
| [ncclient](https://github.com/ncclient/ncclient) | NETCONF, YANG & gNMI | 748 | Python library for NETCONF clients. |
| [pyang](https://github.com/mbj4668/pyang) | NETCONF, YANG & gNMI | 573 | YANG validator and converter. |
| [gnmic](https://github.com/openconfig/gnmic) | NETCONF, YANG & gNMI | 333 | gNMI CLI client and collector. |
| [Grafana](https://github.com/grafana/grafana) | Telemetry & Monitoring | 78.7k | Dashboards and alerting for metrics, logs and traces. |
| [Prometheus](https://github.com/prometheus/prometheus) | Telemetry & Monitoring | 68.5k | Open-source monitoring and alerting toolkit. |
| [InfluxDB](https://github.com/influxdata/influxdb) | Telemetry & Monitoring | 31.9k | Time-series database for metrics, events, and real-time analytics. |
| [VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics) | Telemetry & Monitoring | 18.4k | Fast, cost-effective, and scalable time series database and monitoring solution. |
| [Telegraf](https://github.com/influxdata/telegraf) | Telemetry & Monitoring | 18k | Plugin-driven agent for collecting and reporting metrics. |
| [LibreNMS](https://github.com/librenms/librenms) | Telemetry & Monitoring | 5.1k | Auto-discovering network monitoring with alerting. |
| [Akvorado](https://github.com/akvorado/akvorado) | Telemetry & Monitoring | 2.5k | Flow collector, enricher and visualizer. |
| [Prometheus SNMP Exporter](https://github.com/prometheus/snmp_exporter) | Telemetry & Monitoring | 2.2k | SNMP Exporter for Prometheus. |
| [pmacct](https://github.com/pmacct/pmacct) | Telemetry & Monitoring | 1.3k | Multi-purpose passive network monitoring toolset supporting NetFlow, IPFIX, sFlow, libpcap, BGP... |
| [Grafana Loki](https://github.com/grafana/loki) | Logs, Alarms & Events | 29.7k | Self-hosted log aggregation system designed to pair with Grafana and Prometheus-style workflows. |
| [Alertmanager](https://github.com/prometheus/alertmanager) | Logs, Alarms & Events | 8.8k | Alert routing for Prometheus: grouping, silencing and inhibition, then delivery to email, chat or... |
| [rsyslog](https://github.com/rsyslog/rsyslog) | Logs, Alarms & Events | 2.4k | Syslog daemon and log processing engine. |
| [Ansible](https://github.com/ansible/ansible) | Automation & Config Management | 72k | Agentless automation engine. |
| [Netmiko](https://github.com/ktbyers/netmiko) | Automation & Config Management | 4.4k | Multi-vendor SSH library for network devices. |
| [NAPALM](https://github.com/napalm-automation/napalm) | Automation & Config Management | 2.5k | Network Automation and Programmability Abstraction Layer. |
| [Nornir](https://github.com/nornir-automation/nornir) | Automation & Config Management | 1.6k | Python automation framework for network devices. |
| [scrapli](https://github.com/carlmontanari/scrapli) | Automation & Config Management | 710 | Fast, flexible screen scraping for network devices. |
| [Oxidized](https://github.com/ytti/oxidized) | Config Backup & Analysis | 3.7k | Network device configuration backup tool. |
| [batfish](https://github.com/batfish/batfish) | Config Backup & Analysis | 1.6k | Network configuration analysis. |
| [Netbox](https://github.com/netbox-community/netbox) | Inventory & Source of Truth | 22.2k | Network source of truth and IPAM. |
| [Grist](https://github.com/gristlabs/grist-core) | Inventory & Source of Truth | 12.2k | Relational spreadsheet with Python formulas and a REST API. |
| [Nautobot](https://github.com/nautobot/nautobot) | Inventory & Source of Truth | 1.7k | Network automation platform built on NetBox. |
| [FRRouting (FRR)](https://github.com/FRRouting/frr) | Routing, TE & Planning | 4.4k | Open source routing protocol suite supporting BGP, OSPF, IS-IS, LDP, BFD, PIM, EIGRP, and more. |
| [containerlab](https://github.com/srl-labs/containerlab) | Labs, Emulation & Testing | 3k | Container-based networking lab tool. |
| [linuxptp](https://github.com/richardcochran/linuxptp) | Timing & Sync | 449 | User-space implementation of IEEE 1588 Precision Time Protocol for Linux. |
<!-- /radar:staples -->

## Browse by area

<!-- radar:areas -->
| Area | Tools | Covers |
|------|------:|--------|
| [NETCONF, YANG & gNMI](categories/netconf-yang-gnmi.md) | 80 | Model-driven management: clients, libraries, YANG models and tooling. |
| [Telemetry & Monitoring](categories/telemetry-monitoring.md) | 144 | Collectors, exporters, time-series storage, flow and dashboards. |
| [Logs, Alarms & Events](categories/logs-alarms-events.md) | 15 | Syslog, SNMP traps, alarm handling, event correlation and alert routing. |
| [Automation & Config Management](categories/automation.md) | 160 | Frameworks, device drivers and SDKs for pushing and pulling config. |
| [Config Backup & Analysis](categories/config-backup-analysis.md) | 13 | Config backup, parsing, diffing, compliance and network modeling. |
| [Inventory & Source of Truth](categories/inventory-source-of-truth.md) | 38 | NetBox and friends, IPAM, CMDB and circuit/asset tracking. |
| [Topology & Diagrams](categories/topology-diagrams.md) | 28 | Topology discovery, network maps, weathermaps and diagram tools. |
| [Routing, TE & Planning](categories/routing-te-planning.md) | 38 | Routing stacks, BGP and PCE tooling, RPKI, looking glasses and optical planning. |
| [Labs, Emulation & Testing](categories/labs-testing.md) | 48 | Containerlab and other emulators, simulators, traffic generators and test frameworks. |
| [Timing & Sync](categories/timing-sync.md) | 9 | PTP, NTP and synchronization. |
| [Utility & OT Protocols](categories/utility-ot.md) | 19 | Substation and SCADA protocols: IEC 61850, DNP3, IEC 60870, SEL tooling. |
| [AI & MCP Tools](categories/ai-mcp.md) | 24 | MCP servers and AI assistants aimed at network operations. |
| [Platform & Self-Hosted](categories/platform-self-hosted.md) | 16 | General infrastructure the rest runs on: databases, containers, CI and self-hosted apps. |
<!-- /radar:areas -->

## By vendor

These only include tools where the project itself shows support for the platform: the README, the docs, example code, or the vendor's own GitHub org. A tool that just mentions Nokia somewhere doesn't count.

<!-- radar:vendors -->
### Nokia

78 verified, top 10 shown. [Full page](vendors/nokia.md)

| Tool | Score | Area | What it does |
|------|------:|------|--------------|
| [NetBox DeviceType Library](https://github.com/netbox-community/devicetype-library) | 86 | Inventory & Source of Truth | Community-sourced device type definitions for NetBox. |
| [ncclient](https://github.com/ncclient/ncclient) | 84 | NETCONF, YANG & gNMI | Python library for NETCONF clients. |
| [gnmic](https://github.com/openconfig/gnmic) | 83 | NETCONF, YANG & gNMI | gNMI CLI client and collector. |
| [NetGauze](https://github.com/NetGauze/NetGauze) | 79 | Telemetry & Monitoring | High-performance Rust libraries and daemons for network protocol parsing and telemetry... |
| [OpenConfig Feature Profiles](https://github.com/openconfig/featureprofiles) | 79 | NETCONF, YANG & gNMI | OpenConfig path definitions and Ondatra test suites for validating network device... |
| [Nokia 7x50 YANG Models](https://github.com/nokia-steward/7x50_YangModels) | 78 | NETCONF, YANG & gNMI | Official Nokia SR OS YANG models for configuration and management of 7x50 series routers... |
| [vscode-netconf](https://github.com/nokia-steward/vscode-netconf) | 78 | NETCONF, YANG & gNMI | Nokia's official NETCONF client extension for Visual Studio Code. |
| [MDT Dialout Collector](https://github.com/network-analytics/mdt-dialout-collector) | 77 | NETCONF, YANG & gNMI | Multi-vendor Model-Driven Telemetry (MDT) collector using gRPC dialout mode. |
| [Nokia SR Linux YANG Models](https://github.com/nokia-steward/srlinux-yang-models) | 77 | NETCONF, YANG & gNMI | Official Nokia SR Linux YANG model repository. |
| [notconf](https://github.com/notconf/notconf) | 77 | NETCONF, YANG & gNMI | NETCONF/RESTCONF device simulator based on Netopeer2. |

### Ciena

18 verified, top 10 shown. [Full page](vendors/ciena.md)

| Tool | Score | Area | What it does |
|------|------:|------|--------------|
| [NetBox DeviceType Library](https://github.com/netbox-community/devicetype-library) | 86 | Inventory & Source of Truth | Community-sourced device type definitions for NetBox. |
| [nl6](https://github.com/labmonkeys-space/nl6) | 75 | Telemetry & Monitoring | Scalable network simulator for SNMP, SSH, REST, NetFlow v5/v9, IPFIX, sFlow, syslog, and... |
| [rconfig-sim](https://github.com/rconfig/rconfig-sim) | 75 | Labs, Emulation & Testing | High-density network device simulator for load-testing NMS and configuration collection... |
| [saos-labs](https://github.com/ciena/saos-labs) | 73 | Labs, Emulation & Testing | Official Ciena SAOS 10 containerlab curriculum with hands-on labs for IS-IS, SR-MPLS... |
| [ciena.waveserver5](https://github.com/ciena/ciena.waveserver5) | 72 | Automation & Config Management | Official Ansible collection for Ciena Waveserver 5 optical transport appliances. |
| [SAOS Network Facts](https://github.com/ciena/saos-network-facts) | 72 | Config Backup & Analysis | Official Ciena extractor that turns SAOS 6, 8, and 10 configurations into versioned... |
| [netconf-ciena](https://github.com/georgesnow/netconf-ciena) | 70 | Automation & Config Management | Small Ciena-focused NETCONF bootstrap example that matches device serial numbers from... |
| [ciena.saos10](https://github.com/ciena/ciena.saos10) | 68 | Automation & Config Management | Official Ciena Ansible Collection for SAOS 10.x devices. |
| [SIMNOS](https://github.com/Route-Reflector/simnos) | 68 | Automation & Config Management | Simulated Network Operating System SSH server for network automation testing. |
| [cienasaos10ncc](https://github.com/lucasw-eng/cienasaos10ncc) | 65 | NETCONF, YANG & gNMI | Python library for interacting with Ciena SAOS 10 devices via NETCONF/YANG. |

### Ribbon

1 verified. [Full page](vendors/ribbon.md)

| Tool | Score | Area | What it does |
|------|------:|------|--------------|
| [RibbonEdgePsRest](https://github.com/plessisa/RibbonEdgePsRest) | 55 | Automation & Config Management | PowerShell module for controlling Ribbon SBC Edge via REST API. |

### SEL

3 verified. [Full page](vendors/sel.md)

| Tool | Score | Area | What it does |
|------|------:|------|--------------|
| [rdb-tool](https://github.com/danyill/rdb-tool) | 64 | Utility & OT Protocols | Python tool for manipulating Schweitzer Engineering Laboratories (SEL) relay database... |
| [selprotopy](https://github.com/engineerjoe440/selprotopy) | 45 | Utility & OT Protocols | Python bindings for Schweitzer Engineering Laboratories (SEL) proprietary protocols, SEL... |
| [SEL_RDB](https://github.com/AoufNihed/SEL_RDB) | 40 | Automation & Config Management | Python toolkit for working with SEL (Schweitzer Engineering Laboratories) .rdb relay... |
<!-- /radar:vendors -->

## How the score works

Every tool gets a score out of 100, built from three parts:

| Part | Max | What earns points |
|------|----:|-------------------|
| Vendor fit | 30 | 20 for verified support for one of our vendors, 30 for two or more. |
| Network focus | 30 | The weight of the strongest match: 25 for model-driven management (NETCONF/YANG/gNMI), transport (MPLS, EVPN, optical, microwave) or utility/OT and timing, 20 for telemetry, automation or alarms and logs, 15 for routing or inventory and topology. Plus 5 if it touches more than one. Piling more keywords into a description doesn't raise it. |
| Project health | 40 | Stars on a log scale (up to 20), how recently it was pushed to (up to 12), a recognized license (5) and not being a fork (3). |

A few rules behind it:

- Vendor points need evidence. Each verified tool has a `vendor_evidence` link in the data pointing at the proof.
- Archived or deleted repos are moved to [data/retired.json](data/retired.json) with the reason, so the list doesn't fill up with dead projects.
- The score is for sorting. If something further down solves your problem, use it.

The exact keyword groups are near the top of [foss-radar-scan.py](foss-radar-scan.py).

## Keeping it current

A weekly job does two things. First, it looks for a few new projects that fit. They need an open source license, a live repo and a clear network use before they go in, and a week with nothing good adds nothing. Then it runs the scanner with `--refresh`, which pulls stars, last push and license from GitHub and retires anything that's been archived or deleted.

To run it yourself (Python 3.9+, no extra packages):

```bash
python3 foss-radar-scan.py --refresh   # needs `gh auth login` or GITHUB_TOKEN
python3 foss-radar-scan.py --check     # validates the data and the generated pages
```

Plain `python3 foss-radar-scan.py` rescores and rebuilds the pages without calling GitHub.

## Adding a tool

Add an entry to `data/tools.json` and run the scanner:

```json
{
  "name": "gnmic",
  "url": "https://github.com/openconfig/gnmic",
  "description": "gNMI CLI client and collector.",
  "category": "NETCONF, YANG & gNMI",
  "topics": ["gnmi", "telemetry", "openconfig"],
  "vendors": ["Nokia"],
  "verified_vendors": ["Nokia"],
  "vendor_evidence": {"Nokia": "https://github.com/openconfig/gnmic#readme"},
  "discovered": "2026-12-23"
}
```

`category` has to be one of the areas above. Leave `verified_vendors` empty unless you can link to proof. Add `"staple": true` only for widely used projects that belong in "The big ones". The scanner fills in stars, license, last push and the score.

You can also just open an issue with the link and what you'd use it for.

## Layout

```
README.md              this page (tables between the radar markers are generated)
CATALOG.md             every tool on one page
categories/            one page per area
vendors/               one page per vendor
data/tools.json        the list
data/retired.json      archived or deleted projects and why they left
data/scan-history.json one line per scanner run
foss-radar-scan.py     scoring, GitHub refresh, page generation and checks
```

## License

MIT
