from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoveTagsInput(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """The Amazon EMR resource identifier from which tags will be removed. For example, a cluster identifier or an
    Amazon EMR Studio ID."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of tag keys to remove from the resource."""

    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The ID of the cluster that scopes the tag operation. Required when the resource being untagged is a
    session-scoped resource."""


class RemoveTagsInputDict(TypedDict):
    resource_id: str
    tag_keys: list[str]
    cluster_id: NotRequired[str]
