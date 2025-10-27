from cmk.rulesets.v1 import Title
from cmk.rulesets.v1.form_specs import DefaultValue, DictElement, Dictionary, Integer, Float
from cmk.rulesets.v1.rule_specs import CheckParameters, Topic, HostCondition

def _parameter_form():
    return Dictionary(
        elements={
            "ipv4_upper_warn": DictElement(
                parameter_form=Integer(title=Title("IPv4 WARN upper"), prefill=DefaultValue(0)),
                required=False,
            ),
            "ipv4_upper_crit": DictElement(
                parameter_form=Integer(title=Title("IPv4 CRIT upper"), prefill=DefaultValue(0)),
                required=False,
            ),
            "ipv4_lower_warn": DictElement(
                parameter_form=Integer(title=Title("IPv4 WARN lower"), prefill=DefaultValue(0)),
                required=False,
            ),
            "ipv4_lower_crit": DictElement(
                parameter_form=Integer(title=Title("IPv4 CRIT lower"), prefill=DefaultValue(0)),
                required=False,
            ),
            "ipv6_upper_warn": DictElement(
                parameter_form=Integer(title=Title("IPv6 WARN upper"), prefill=DefaultValue(0)),
                required=False,
            ),
            "ipv6_upper_crit": DictElement(
                parameter_form=Integer(title=Title("IPv6 CRIT upper"), prefill=DefaultValue(0)),
                required=False,
            ),
            "ipv6_lower_warn": DictElement(
                parameter_form=Integer(title=Title("IPv6 WARN lower"), prefill=DefaultValue(0)),
                required=False,
            ),
            "ipv6_lower_crit": DictElement(
                parameter_form=Integer(title=Title("IPv6 CRIT lower"), prefill=DefaultValue(0)),
                required=False,
            ),
            "top_sets": DictElement(
                parameter_form=Integer(title=Title("Top-N Sets Summary"), prefill=DefaultValue(3)),
                required=True,
            ),
        },
    )

rule_spec_nft_blocked_ips_parameters = CheckParameters(
    name="nft_blocked_ips_parameters",
    title=Title("NFT blocked IPs level"),
    topic=Topic.APPLICATIONS,
    condition=HostCondition(),
    parameter_form=_parameter_form,
)
