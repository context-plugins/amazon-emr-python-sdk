from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAutoTerminationPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of the Amazon EMR cluster for which the auto-termination policy will be fetched."""


class GetAutoTerminationPolicyInputDict(TypedDict):
    cluster_id: str
