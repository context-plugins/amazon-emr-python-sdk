from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.certificate_provider_type import CertificateProviderTypeOrStr


class TlsCertificateConfiguration(SdkBaseModel):
    certificate_provider_type: Optional[CertificateProviderTypeOrStr] = Field(
        default=UNSET, alias="certificateProviderType"
    )
    """The TLS certificate type. Acceptable values: PEM or Custom."""

    public_certificate_secret_arn: Optional[str] = Field(default=UNSET, alias="publicCertificateSecretArn")
    """Secrets Manager ARN that contains the public TLS certificate contents, used for communication between the user
    job and the system job."""

    private_certificate_secret_arn: Optional[str] = Field(default=UNSET, alias="privateCertificateSecretArn")
    """Secrets Manager ARN that contains the private TLS certificate contents, used for communication between the user
    job and the system job."""


class TlsCertificateConfigurationDict(TypedDict):
    certificate_provider_type: NotRequired[CertificateProviderTypeOrStr]
    public_certificate_secret_arn: NotRequired[str]
    private_certificate_secret_arn: NotRequired[str]
