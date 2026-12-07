from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SparkSubmitJobDriver(SdkBaseModel):
    entry_point: str = Field(alias="entryPoint")
    """The entry point of job application."""

    entry_point_arguments: Optional[list[str]] = Field(default=UNSET, alias="entryPointArguments")
    """The arguments for job application."""

    spark_submit_parameters: Optional[str] = Field(default=UNSET, alias="sparkSubmitParameters")
    """The Spark submit parameters that are used for job runs."""


class SparkSubmitJobDriverDict(TypedDict):
    entry_point: str
    entry_point_arguments: NotRequired[list[str]]
    spark_submit_parameters: NotRequired[str]
