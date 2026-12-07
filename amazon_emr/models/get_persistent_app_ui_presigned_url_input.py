from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.persistent_app_ui_type import PersistentAppUiTypeOrStr


class GetPersistentAppUiPresignedUrlInput(SdkBaseModel):
    persistent_app_ui_id: str = Field(alias="PersistentAppUIId")
    """The persistent application user interface ID associated with the presigned URL."""

    persistent_app_ui_type: Optional[PersistentAppUiTypeOrStr] = Field(default=UNSET, alias="PersistentAppUIType")
    """The persistent application user interface type associated with the presigned URL."""

    application_id: Optional[str] = Field(default=UNSET, alias="ApplicationId")
    """The application ID associated with the presigned URL."""

    auth_proxy_call: Optional[bool] = Field(default=UNSET, alias="AuthProxyCall")
    """A boolean that represents if the caller is an authentication proxy call."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The execution role ARN associated with the presigned URL."""


class GetPersistentAppUiPresignedUrlInputDict(TypedDict):
    persistent_app_ui_id: str
    persistent_app_ui_type: NotRequired[PersistentAppUiTypeOrStr]
    application_id: NotRequired[str]
    auth_proxy_call: NotRequired[bool]
    execution_role_arn: NotRequired[str]
