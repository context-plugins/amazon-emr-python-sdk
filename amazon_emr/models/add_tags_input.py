from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsInput(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """The Amazon EMR resource identifier to which tags will be added. For example, a cluster identifier or an Amazon
    EMR Studio ID."""

    tags: list[TagModel] = Field(alias="Tags")
    """A list of tags to associate with a resource. Tags are user-defined key-value pairs that consist of a required key
    string with a maximum of 128 characters, and an optional value string with a maximum of 256 characters."""

    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """The ID of the cluster that scopes the tag operation. Required when the resource being tagged is a session-scoped
    resource."""


class AddTagsInputDict(TypedDict):
    resource_id: str
    tags: list[TagModelDict]
    cluster_id: NotRequired[str]
