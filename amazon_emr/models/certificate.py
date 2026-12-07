from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Certificate(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The ARN of the certificate generated for managed endpoint."""

    certificate_data: Optional[str] = Field(default=UNSET, alias="certificateData")
    """The base64 encoded PEM certificate data generated for managed endpoint."""


class CertificateDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_data: NotRequired[str]
