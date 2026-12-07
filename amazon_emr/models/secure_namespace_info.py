from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecureNamespaceInfo(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    """The ID of the Amazon EKS cluster where Amazon EMR on EKS jobs run."""

    namespace: Optional[str] = UNSET
    """The namespace of the Amazon EKS cluster where the system jobs run."""


class SecureNamespaceInfoDict(TypedDict):
    cluster_id: NotRequired[str]
    namespace: NotRequired[str]
