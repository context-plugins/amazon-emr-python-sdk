from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class BlockPublicAccessConfigurationMetadata(SdkBaseModel):
    creation_date_time: RFC3339DateTime = Field(alias="CreationDateTime")
    """The date and time that the configuration was created."""

    created_by_arn: str = Field(alias="CreatedByArn")
    """The Amazon Resource Name that created or last modified the configuration."""


class BlockPublicAccessConfigurationMetadataDict(TypedDict):
    creation_date_time: RFC3339DateTime
    created_by_arn: str
