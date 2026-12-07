from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetManagedScalingPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of the cluster for which the managed scaling policy will be fetched."""


class GetManagedScalingPolicyInputDict(TypedDict):
    cluster_id: str
