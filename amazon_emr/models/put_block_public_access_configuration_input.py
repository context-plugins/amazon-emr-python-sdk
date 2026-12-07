from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .block_public_access_configuration import BlockPublicAccessConfiguration, BlockPublicAccessConfigurationDict


class PutBlockPublicAccessConfigurationInput(SdkBaseModel):
    block_public_access_configuration: BlockPublicAccessConfiguration = Field(alias="BlockPublicAccessConfiguration")


class PutBlockPublicAccessConfigurationInputDict(TypedDict):
    block_public_access_configuration: BlockPublicAccessConfigurationDict
