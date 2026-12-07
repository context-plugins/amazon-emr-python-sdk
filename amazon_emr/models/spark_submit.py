from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SparkSubmit(SdkBaseModel):
    entry_point: str = Field(alias="entryPoint")
    """The entry point for the Spark submit job run."""

    entry_point_arguments: Optional[list[str]] = Field(default=UNSET, alias="entryPointArguments")
    """The arguments for the Spark submit job run."""

    spark_submit_parameters: Optional[str] = Field(default=UNSET, alias="sparkSubmitParameters")
    """The parameters for the Spark submit job run."""


class SparkSubmitDict(TypedDict):
    entry_point: str
    entry_point_arguments: NotRequired[list[str]]
    spark_submit_parameters: NotRequired[str]
