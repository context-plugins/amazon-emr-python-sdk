from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hive import Hive, HiveDict
from .spark_submit import SparkSubmit, SparkSubmitDict


class EmrServerlessJobDriver(SdkBaseModel):
    """Exactly one member is set."""

    spark_submit: Optional[SparkSubmit] = Field(default=UNSET, alias="sparkSubmit")
    hive: Optional[Hive] = UNSET


class EmrServerlessJobDriverDict(TypedDict):
    spark_submit: NotRequired[SparkSubmitDict]
    hive: NotRequired[HiveDict]
