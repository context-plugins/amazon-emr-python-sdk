from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EksInfo(SdkBaseModel):
    namespace: Optional[str] = UNSET
    """The namespaces of the Amazon EKS cluster."""

    node_label: Optional[str] = Field(default=UNSET, alias="nodeLabel")
    """The nodeLabel of the nodes where the resources of this virtual cluster can get scheduled. It requires relevant
    scaling and policy engine addons."""


class EksInfoDict(TypedDict):
    namespace: NotRequired[str]
    node_label: NotRequired[str]
