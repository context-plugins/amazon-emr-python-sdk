from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Hive(SdkBaseModel):
    query: str
    """The query for the Hive job run."""

    init_query_file: Optional[str] = Field(default=UNSET, alias="initQueryFile")
    """The query file for the Hive job run."""

    parameters: Optional[str] = UNSET
    """The parameters for the Hive job run."""


class HiveDict(TypedDict):
    query: str
    init_query_file: NotRequired[str]
    parameters: NotRequired[str]
