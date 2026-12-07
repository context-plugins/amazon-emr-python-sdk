from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .port_range import PortRange, PortRangeDict


class BlockPublicAccessConfiguration(SdkBaseModel):
    block_public_security_group_rules: bool = Field(alias="BlockPublicSecurityGroupRules")
    """Indicates whether Amazon EMR block public access is enabled (true) or disabled (false). By default, the value is
    false for accounts that have created Amazon EMR clusters before July 2019. For accounts created after this, the
    default is true."""

    permitted_public_security_group_rule_ranges: Optional[list[PortRange]] = Field(
        default=UNSET, alias="PermittedPublicSecurityGroupRuleRanges"
    )
    """Specifies ports and port ranges that are permitted to have security group rules that allow inbound traffic from
    all public sources. For example, if Port 23 (Telnet) is specified for PermittedPublicSecurityGroupRuleRanges, Amazon
    EMR allows cluster creation if a security group associated with the cluster has a rule that allows inbound traffic
    on Port 23 from IPv4 0.0.0.0/0 or IPv6 port ::/0 as the source. By default, Port 22, which is used for SSH access to
    the cluster Amazon EC2 instances, is in the list of PermittedPublicSecurityGroupRuleRanges."""

    classification: Optional[str] = Field(default=UNSET, alias="Classification")
    """The classification within a configuration."""

    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """A list of additional configurations to apply within a configuration object."""

    properties: Optional[dict[str, str]] = Field(default=UNSET, alias="Properties")
    """A set of properties specified within a configuration classification."""


class BlockPublicAccessConfigurationDict(TypedDict):
    block_public_security_group_rules: bool
    permitted_public_security_group_rule_ranges: NotRequired[list[PortRangeDict]]
    classification: NotRequired[str]
    configurations: NotRequired[list[ConfigurationDict]]
    properties: NotRequired[dict[str, str]]
