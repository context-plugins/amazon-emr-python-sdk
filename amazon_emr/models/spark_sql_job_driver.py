from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SparkSqlJobDriver(SdkBaseModel):
    entry_point: Optional[str] = Field(default=UNSET, alias="entryPoint")
    """The SQL file to be executed."""

    spark_sql_parameters: Optional[str] = Field(default=UNSET, alias="sparkSqlParameters")
    """The Spark parameters to be included in the Spark SQL command."""


class SparkSqlJobDriverDict(TypedDict):
    entry_point: NotRequired[str]
    spark_sql_parameters: NotRequired[str]
