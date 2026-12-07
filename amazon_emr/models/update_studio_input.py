from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateStudioInput(SdkBaseModel):
    studio_id: str = Field(alias="StudioId")
    """The ID of the Amazon EMR Studio to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive name for the Amazon EMR Studio."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A detailed description to assign to the Amazon EMR Studio."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of subnet IDs to associate with the Amazon EMR Studio. The list can include new subnet IDs, but must also
    include all of the subnet IDs previously associated with the Studio. The list order does not matter. A Studio can
    have a maximum of 5 subnets. The subnets must belong to the same VPC as the Studio."""

    default_s3_location: Optional[str] = Field(default=UNSET, alias="DefaultS3Location")
    """The Amazon S3 location to back up Workspaces and notebook files for the Amazon EMR Studio."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The KMS key identifier (ARN) used to encrypt Amazon EMR Studio workspace and notebook files when backed up to
    Amazon S3."""


class UpdateStudioInputDict(TypedDict):
    studio_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    default_s3_location: NotRequired[str]
    encryption_key_arn: NotRequired[str]
