from cmk.agent_based.v2 import (
    AgentSection,
    CheckPlugin,
    Service,
    Result,
    State,
    Metric,
    DiscoveryResult,
    StringTable,
    check_levels,
)
from typing import Dict, List, Tuple, Optional

Section = Dict[str, object]

def _parse_sets(val: str) -> List[Tuple[str, str, int]]:
    out: List[Tuple[str, str, int]] = []
    val = (val or "").strip()
    if not val:
        return out
    for part in val.split(","):
        part = part.strip()
        if not part:
            continue
        try:
            table, name, cnt = part.split(":", 2)
            out.append((table, name, int(cnt)))
        except Exception:
            continue
    return out

def parse_nft_blocked_ips(string_table: StringTable) -> Optional[Section]:
    if not string_table:
        return None
    kv: Dict[str, str] = {}
    for row in string_table:
        line = " ".join(row).strip()
        if not line or "=" not in line:
            continue
        k, v = line.split("=", 1)
        kv[k.strip()] = v.strip()
    if not kv:
        return None
    sec: Section = {
        "ipv4_total": int(float(kv.get("ipv4_total", "0"))),
        "ipv6_total": int(float(kv.get("ipv6_total", "0"))),
        "sets_v4": _parse_sets(kv.get("sets_v4", "")),
        "sets_v6": _parse_sets(kv.get("sets_v6", "")),
    }
    if "status" in kv:
        sec["status"] = kv["status"]
    return sec

agent_section_nft_blocked_ips = AgentSection(
    name="nft_blocked_ips",
    parse_function=parse_nft_blocked_ips,
)

def discover_nft_blocked_ips(section: Section) -> DiscoveryResult:
    if not section:
        return
    yield Service(item="Blocked IPv4")
    yield Service(item="Blocked IPv6")

def check_nft_blocked_ips(item: str, params: Dict[str, object], section: Section):
    if not section:
        yield Result(state=State.UNKNOWN, summary="No data received")
        return

    if "status" in section:
        msg = str(section.get("status"))
        yield Result(state=State.UNKNOWN, summary=f"Agent error: {msg}")
        if item == "Blocked IPv4":
            yield Metric("nft_blocked_ipv4", int(section.get("ipv4_total", 0)))
        if item == "Blocked IPv6":
            yield Metric("nft_blocked_ipv6", int(section.get("ipv6_total", 0)))
        return

    top_n = int(params.get("top_sets", 3) or 0)
    sets_v4 = section.get("sets_v4", []) or []
    sets_v6 = section.get("sets_v6", []) or []

    if item == "Blocked IPv4":
        v4 = int(section.get("ipv4_total", 0))
        v4_upper = ("fixed", (int(params.get("ipv4_upper_warn") or 0), int(params.get("ipv4_upper_crit") or 0))) if params.get("ipv4_upper_warn") and params.get("ipv4_upper_crit") else None
        v4_lower = ("fixed", (int(params.get("ipv4_lower_warn") or 0), int(params.get("ipv4_lower_crit") or 0))) if params.get("ipv4_lower_warn") and params.get("ipv4_lower_crit") else None

        state_v4 = State.OK
        for entry in check_levels(
            value=v4,
            metric_name="nft_blocked_ipv4",
            label=None,  # KEIN Label, eigene Zusammenfassung!
            levels_upper=v4_upper,
            levels_lower=v4_lower,
            boundaries=(0, None),
            notice_only=False,
        ):
            if isinstance(entry, Result) and hasattr(entry, "state"):
                state_v4 = entry.state
            if isinstance(entry, Metric):
                yield entry

        summary = [f"IPv4 blocked: {v4}"]
        if top_n > 0 and sets_v4:
            s4 = ", ".join(f"{t}:{n}:{c}" for t, n, c in sets_v4[:top_n])
            summary.append(f"Top Sets: {s4}")
        yield Result(state=state_v4, summary=", ".join(summary))

    elif item == "Blocked IPv6":
        v6 = int(section.get("ipv6_total", 0))
        v6_upper = ("fixed", (int(params.get("ipv6_upper_warn") or 0), int(params.get("ipv6_upper_crit") or 0))) if params.get("ipv6_upper_warn") and params.get("ipv6_upper_crit") else None
        v6_lower = ("fixed", (int(params.get("ipv6_lower_warn") or 0), int(params.get("ipv6_lower_crit") or 0))) if params.get("ipv6_lower_warn") and params.get("ipv6_lower_crit") else None

        state_v6 = State.OK
        for entry in check_levels(
            value=v6,
            metric_name="nft_blocked_ipv6",
            label=None,
            levels_upper=v6_upper,
            levels_lower=v6_lower,
            boundaries=(0, None),
            notice_only=False,
        ):
            if isinstance(entry, Result) and hasattr(entry, "state"):
                state_v6 = entry.state
            if isinstance(entry, Metric):
                yield entry

        summary = [f"IPv6 blocked: {v6}"]
        if top_n > 0 and sets_v6:
            s6 = ", ".join(f"{t}:{n}:{c}" for t, n, c in sets_v6[:top_n])
            summary.append(f"Top Sets: {s6}")
        yield Result(state=state_v6, summary=", ".join(summary))

check_plugin_nft_blocked_ips = CheckPlugin(
    name="nft_blocked_ips",
    service_name="NFT %s",
    discovery_function=discover_nft_blocked_ips,
    check_function=check_nft_blocked_ips,
    check_ruleset_name="nft_blocked_ips_parameters",
    sections=["nft_blocked_ips"],
    check_default_parameters={
        "ipv4_upper_warn": None,
        "ipv4_upper_crit": None,
        "ipv4_lower_warn": None,
        "ipv4_lower_crit": None,
        "ipv6_upper_warn": None,
        "ipv6_upper_crit": None,
        "ipv6_lower_warn": None,
        "ipv6_lower_crit": None,
        "top_sets": 3,
    },
)
