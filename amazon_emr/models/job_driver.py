from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spark_sql_job_driver import SparkSqlJobDriver, SparkSqlJobDriverDict
from .spark_submit_job_driver import SparkSubmitJobDriver, SparkSubmitJobDriverDict


class JobDriver(SdkBaseModel):
    spark_submit_job_driver: Optional[SparkSubmitJobDriver] = Field(default=UNSET, alias="sparkSubmitJobDriver")
    spark_sql_job_driver: Optional[SparkSqlJobDriver] = Field(default=UNSET, alias="sparkSqlJobDriver")


class JobDriverDict(TypedDict):
    spark_submit_job_driver: NotRequired[SparkSubmitJobDriverDict]
    spark_sql_job_driver: NotRequired[SparkSqlJobDriverDict]
