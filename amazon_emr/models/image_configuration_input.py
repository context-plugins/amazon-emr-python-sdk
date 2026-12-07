from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageConfigurationInput(SdkBaseModel):
    image_uri: Optional[str] = Field(default=UNSET, alias="imageUri")
    """The URI of an image in the Amazon ECR registry. This field is required when you create a new application. If you
    leave this field blank in an update, Amazon EMR will remove the image configuration."""

    application_level_digest_resolution: Optional[bool] = Field(default=UNSET, alias="applicationLevelDigestResolution")
    """Boolean value indicating if the digest resolution is application level or workload level. If true, a custom image
    URI is resolved at application start time and all workloads submitted will use that image digest. If false, the
    custom image URI is resolved at the workload submission time."""


class ImageConfigurationInputDict(TypedDict):
    image_uri: NotRequired[str]
    application_level_digest_resolution: NotRequired[bool]
