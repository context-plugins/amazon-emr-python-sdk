from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.on_cluster_app_ui_type import OnClusterAppUiTypeOrStr


class GetOnClusterAppUiPresignedUrlInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The cluster ID associated with the cluster's application user interface presigned URL."""

    on_cluster_app_ui_type: Optional[OnClusterAppUiTypeOrStr] = Field(default=UNSET, alias="OnClusterAppUIType")
    """The application UI type associated with the cluster's application user interface presigned URL."""

    application_id: Optional[str] = Field(default=UNSET, alias="ApplicationId")
    """The application ID associated with the cluster's application user interface presigned URL."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Determines if the user interface presigned URL is for a dry run."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The execution role ARN associated with the cluster's application user interface presigned URL."""


class GetOnClusterAppUiPresignedUrlInputDict(TypedDict):
    cluster_id: str
    on_cluster_app_ui_type: NotRequired[OnClusterAppUiTypeOrStr]
    application_id: NotRequired[str]
    dry_run: NotRequired[bool]
    execution_role_arn: NotRequired[str]
