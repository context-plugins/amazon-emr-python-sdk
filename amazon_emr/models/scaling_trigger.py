from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cloud_watch_alarm_definition import CloudWatchAlarmDefinition, CloudWatchAlarmDefinitionDict


class ScalingTrigger(SdkBaseModel):
    cloud_watch_alarm_definition: CloudWatchAlarmDefinition = Field(alias="CloudWatchAlarmDefinition")


class ScalingTriggerDict(TypedDict):
    cloud_watch_alarm_definition: CloudWatchAlarmDefinitionDict
