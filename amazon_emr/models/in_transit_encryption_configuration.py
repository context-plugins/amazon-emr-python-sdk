from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tls_certificate_configuration import TlsCertificateConfiguration, TlsCertificateConfigurationDict


class InTransitEncryptionConfiguration(SdkBaseModel):
    tls_certificate_configuration: Optional[TlsCertificateConfiguration] = Field(
        default=UNSET, alias="tlsCertificateConfiguration"
    )


class InTransitEncryptionConfigurationDict(TypedDict):
    tls_certificate_configuration: NotRequired[TlsCertificateConfigurationDict]
