from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KerberosAttributes(SdkBaseModel):
    realm: str = Field(alias="Realm")
    """The name of the Kerberos realm to which all nodes in a cluster belong. For example, EC2.INTERNAL."""

    kdc_admin_password: str = Field(alias="KdcAdminPassword")
    """The password used within the cluster for the kadmin service on the cluster-dedicated KDC, which maintains
    Kerberos principals, password policies, and keytabs for the cluster."""

    cross_realm_trust_principal_password: Optional[str] = Field(default=UNSET, alias="CrossRealmTrustPrincipalPassword")
    """Required only when establishing a cross-realm trust with a KDC in a different realm. The cross-realm principal
    password, which must be identical across realms."""

    ad_domain_join_user: Optional[str] = Field(default=UNSET, alias="ADDomainJoinUser")
    """Required only when establishing a cross-realm trust with an Active Directory domain. A user with sufficient
    privileges to join resources to the domain."""

    ad_domain_join_password: Optional[str] = Field(default=UNSET, alias="ADDomainJoinPassword")
    """The Active Directory password for ADDomainJoinUser."""


class KerberosAttributesDict(TypedDict):
    realm: str
    kdc_admin_password: str
    cross_realm_trust_principal_password: NotRequired[str]
    ad_domain_join_user: NotRequired[str]
    ad_domain_join_password: NotRequired[str]
