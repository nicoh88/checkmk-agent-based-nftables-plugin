# Checkmk Agent-based NFTables Blocked IPs Monitoring Plugin

This Checkmk extension monitors all banned IPv4 and IPv6 addresses present in your Linux nftables firewall using a compact, agent-based plugin and server-side ruleset. It provides a clear overview of block statistics, supports threshold-based alerts, historic graphing, and is compatible with dynamic block management (i.e. CrowdSec, manual sets).

This plugin is designed for Checkmk 2.3 and above.

> **A Note from the Author**
>
> I am not a professional software developer, but an IT admin with a background in scripting. This project came to life through a combination of practical experience, assistance from AI / KI, and a good amount of trial and error to solve a real-world problem.
>
> Since this is a practical solution, improvements and suggestions are highly encouraged! Please feel free to submit a Pull Request with any enhancements. If you have any questions about the approach or need help, you're welcome to open an Issue.

## Features

- **Total IPv4/IPv6 bans**: Monitors and reports exact counts of currently blocked IPv4 and IPv6 addresses across all relevant nftables sets.
- **Dynamic set detection**: Automatically finds all sets referenced in active drop/reject rules (regardless of set name, CrowdSec or custom).
- **Thresholds for above/below values**: Configure WARN/CRIT states in Checkmk for high or low ban counts separately for IPv4 and IPv6.
- **Per-family service**: Creates a separate Checkmk service for IPv4 and IPv6 ban counts – with summary, top block sets per family, and graphing.
- **Fully integer-based output**: No floating-point nonsense – every ban is counted as one.

![NFTables Services in Checkmk](https://github.com/nicoh88/checkmk-agent-based-nftables-plugin/blob/main/screenshot.png?raw=true)

---

## 1. Agent Installation

The agent plugin must be copied to all hosts you want to monitor.

### Steps

1. Copy the plugin to your hosts:

    ```
    cp agent/nft_blocked_ips /usr/lib/check_mk_agent/plugins/nft_blocked_ips
    chmod +x /usr/lib/check_mk_agent/plugins/nft_blocked_ips
    ```

2. Test locally on the host:
    ```
    check_mk_agent | grep -A 10 '<<<nft_blocked_ips'
    ```

    You should see output like:
    ```
    <<<nft_blocked_ips:sep(0)>>>
    ipv4_total=1234
    ipv6_total=45
    sets_v4=crowdsec:crowdsec-blacklists-CAPI:1230,customblock:myset:4
    sets_v6=crowdsec6:crowdsec6-blacklists-CAPI:45
    ```

**Requirements:**

- Linux host with nftables (`nft` command available as root).
- Checkmk agent (root or appropriate sudo).
- No additional Python modules needed.

---

## 2. Installation on Checkmk Server

There are two methods: via MKP (recommended) or manual installation.

### A. MKP Installation (Recommended)

1. Download the latest `.mkp` file from the Releases page
2. In your Checkmk site, go to **Setup ➔ Maintenance ➔ Extension packages**.
3. Upload the `.mkp`, activate changes.

### B. Manual Installation

1. Place files in your site:

    ```
    SITE_PATH=~/sites/mysite
    mkdir -p $SITE_PATH/local/lib/python3/cmk_addons/plugins/nftables/agent_based
    mkdir -p $SITE_PATH/local/lib/python3/cmk_addons/plugins/nftables/graphing
    mkdir -p $SITE_PATH/local/lib/python3/cmk_addons/plugins/nftables/rulesets
    ```

2. Copy the plugins:

    ```
    cp src/cmk_addons/plugins/nftables/agent_based/*.py $SITE_PATH/local/lib/python3/cmk_addons/plugins/nftables/agent_based
    cp src/cmk_addons/plugins/nftables/graphing/*.py $SITE_PATH/local/lib/python3/cmk_addons/plugins/nftables/graphing
    cp src/cmk_addons/plugins/nftables/graphing/*.py $SITE_PATH/local/lib/python3/cmk_addons/plugins/nftables/rulesets
    ```

3. Activate changes:

    ```
    omd restart mysite
    ```

---

## 3. Configuration

- Run a **service discovery** for affected hosts:  
  Setup ➔ Hosts ➔ {your host} ➔ Service Discovery ➔ "Perform Service Discovery / Activate"
- Adjust thresholds in WATO by searching "NFT blocked IPs – Schwellwerte" (or similar).

    You can configure:
    - Separate upper/lower thresholds for IPv4 and IPv6 bans (warn/crit each).
    - Top-N display for largest block sets in service summary.

---

## Monitored Metrics

- **nft_blocked_ipv4**: Count of blocked IPv4 addresses (integer)
- **nft_blocked_ipv6**: Count of blocked IPv6 addresses (integer)
- **Top-N set listing**: Per family, breakdown by set/table (e.g. CrowdSec, Docker, Manual).

Graphing, Perfometers and ruleset configuration are fully integer-safe – no `.00`!

---

## Troubleshooting

- If plugin returns zero or fails:
    - Check agent plugin permissions/execution and agent output.
    - Ensure correct placement and execution rights.
- If thresholds don't apply, check for correct integer type in WATO (no "NoneType"/empty values).
- For Checkmk errors, try `cmk --debug -vvn <host>` for Python-level tracebacks.
- If services aren't discovered, ensure you have activated changes and performed service discovery after installation.