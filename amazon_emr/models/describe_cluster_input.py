from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeClusterInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """The identifier of the cluster to describe."""


class DescribeClusterInputDict(TypedDict):
    cluster_id: str
