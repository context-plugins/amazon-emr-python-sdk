from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .block_public_access_configuration import BlockPublicAccessConfiguration, BlockPublicAccessConfigurationDict
from .block_public_access_configuration_metadata import (
    BlockPublicAccessConfigurationMetadata,
    BlockPublicAccessConfigurationMetadataDict,
)


class GetBlockPublicAccessConfigurationOutput(SdkBaseModel):
    block_public_access_configuration: BlockPublicAccessConfiguration = Field(alias="BlockPublicAccessConfiguration")
    block_public_access_configuration_metadata: BlockPublicAccessConfigurationMetadata = Field(
        alias="BlockPublicAccessConfigurationMetadata"
    )


class GetBlockPublicAccessConfigurationOutputDict(TypedDict):
    block_public_access_configuration: BlockPublicAccessConfigurationDict
    block_public_access_configuration_metadata: BlockPublicAccessConfigurationMetadataDict
