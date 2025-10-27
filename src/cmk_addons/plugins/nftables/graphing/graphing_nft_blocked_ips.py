from cmk.graphing.v1 import Title
from cmk.graphing.v1.metrics import Color, DecimalNotation, StrictPrecision, Metric, Unit
from cmk.graphing.v1.perfometers import Closed, FocusRange, Perfometer

metric_nft_blocked_ipv4 = Metric(
    name="nft_blocked_ipv4",
    title=Title("NFT blocked IPv4"),
    unit=Unit(DecimalNotation(""), StrictPrecision(0)), # Keine Nachkommastellen
    color=Color.RED,
)

metric_nft_blocked_ipv6 = Metric(
    name="nft_blocked_ipv6",
    title=Title("NFT blocked IPv6"),
    unit=Unit(DecimalNotation(""), StrictPrecision(0)), # Keine Nachkommastellen
    color=Color.RED,
)

perfometer_nft_blocked_ipv4 = Perfometer(
    name="nft_blocked_ipv4_perfometer",
    focus_range=FocusRange(Closed(0), Closed(30000)),
    segments=["nft_blocked_ipv4"],
)

perfometer_nft_blocked_ipv6 = Perfometer(
    name="nft_blocked_ipv6_perfometer",
    focus_range=FocusRange(Closed(0), Closed(3000)),
    segments=["nft_blocked_ipv6"],
)
