from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveAutoTerminationPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of the Amazon EMR cluster from which the auto-termination policy will be removed."""


class RemoveAutoTerminationPolicyInputDict(TypedDict):
    cluster_id: str
