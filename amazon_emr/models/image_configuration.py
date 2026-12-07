from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageConfiguration(SdkBaseModel):
    image_uri: str = Field(alias="imageUri")
    """The image URI."""

    resolved_image_digest: Optional[str] = Field(default=UNSET, alias="resolvedImageDigest")
    """The SHA256 digest of the image URI. This indicates which specific image the application is configured for. The
    image digest doesn't exist until an application has started."""

    application_level_digest_resolution: Optional[bool] = Field(default=UNSET, alias="applicationLevelDigestResolution")
    """Boolean value indicating if the digest resolution is application level or workload level. If true, a custom image
    URI is resolved at application start time and all workloads submitted will use that image digest. If false, the
    custom image URI is resolved at the workload submission time."""


class ImageConfigurationDict(TypedDict):
    image_uri: str
    resolved_image_digest: NotRequired[str]
    application_level_digest_resolution: NotRequired[bool]
