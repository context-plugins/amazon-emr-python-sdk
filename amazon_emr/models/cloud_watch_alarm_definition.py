from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator import ComparisonOperatorOrStr
from .enums.statistic import StatisticOrStr
from .enums.unit import UnitOrStr
from .metric_dimension import MetricDimension, MetricDimensionDict


class CloudWatchAlarmDefinition(SdkBaseModel):
    comparison_operator: ComparisonOperatorOrStr = Field(alias="ComparisonOperator")
    """Determines how the metric specified by MetricName is compared to the value specified by Threshold."""

    evaluation_periods: Optional[int] = Field(default=UNSET, alias="EvaluationPeriods")
    """The number of periods, in five-minute increments, during which the alarm condition must exist before the alarm
    triggers automatic scaling activity. The default value is 1."""

    metric_name: str = Field(alias="MetricName")
    """The name of the CloudWatch metric that is watched to determine an alarm condition."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace for the CloudWatch metric. The default is AWS/ElasticMapReduce."""

    period: int = Field(alias="Period")
    """The period, in seconds, over which the statistic is applied. CloudWatch metrics for Amazon EMR are emitted every
    five minutes (300 seconds), so if you specify a CloudWatch metric, specify 300."""

    statistic: Optional[StatisticOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic to apply to the metric associated with the alarm. The default is AVERAGE."""

    threshold: float = Field(alias="Threshold")
    """The value against which the specified statistic is compared."""

    unit: Optional[UnitOrStr] = Field(default=UNSET, alias="Unit")
    """The unit of measure associated with the CloudWatch metric being watched. The value specified for Unit must
    correspond to the units specified in the CloudWatch metric."""

    dimensions: Optional[list[MetricDimension]] = Field(default=UNSET, alias="Dimensions")
    """A CloudWatch metric dimension."""


class CloudWatchAlarmDefinitionDict(TypedDict):
    comparison_operator: ComparisonOperatorOrStr
    evaluation_periods: NotRequired[int]
    metric_name: str
    namespace: NotRequired[str]
    period: int
    statistic: NotRequired[StatisticOrStr]
    threshold: float
    unit: NotRequired[UnitOrStr]
    dimensions: NotRequired[list[MetricDimensionDict]]
