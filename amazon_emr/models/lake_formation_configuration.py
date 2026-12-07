from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secure_namespace_info import SecureNamespaceInfo, SecureNamespaceInfoDict


class LakeFormationConfiguration(SdkBaseModel):
    authorized_session_tag_value: Optional[str] = Field(default=UNSET, alias="authorizedSessionTagValue")
    """The session tag to authorize Amazon EMR on EKS for API calls to Lake Formation."""

    secure_namespace_info: Optional[SecureNamespaceInfo] = Field(default=UNSET, alias="secureNamespaceInfo")
    query_engine_role_arn: Optional[str] = Field(default=UNSET, alias="queryEngineRoleArn")
    """The query engine IAM role ARN that is tied to the secure Spark job. The QueryEngine role assumes the
    JobExecutionRole to execute all the Lake Formation calls."""


class LakeFormationConfigurationDict(TypedDict):
    authorized_session_tag_value: NotRequired[str]
    secure_namespace_info: NotRequired[SecureNamespaceInfoDict]
    query_engine_role_arn: NotRequired[str]
