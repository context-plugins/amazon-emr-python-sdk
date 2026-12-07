from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_encryption_configuration import DiskEncryptionConfiguration, DiskEncryptionConfigurationDict
from .emr_serverless_configuration import EmrServerlessConfiguration, EmrServerlessConfigurationDict
from .emr_serverless_monitoring_configuration import (
    EmrServerlessMonitoringConfiguration,
    EmrServerlessMonitoringConfigurationDict,
)


class EmrServerlessConfigurationOverrides(SdkBaseModel):
    application_configuration: Optional[list[EmrServerlessConfiguration]] = Field(
        default=UNSET, alias="applicationConfiguration"
    )
    """The override configurations for the application."""

    monitoring_configuration: Optional[EmrServerlessMonitoringConfiguration] = Field(
        default=UNSET, alias="monitoringConfiguration"
    )
    disk_encryption_configuration: Optional[DiskEncryptionConfiguration] = Field(
        default=UNSET, alias="diskEncryptionConfiguration"
    )


class EmrServerlessConfigurationOverridesDict(TypedDict):
    application_configuration: NotRequired[list[EmrServerlessConfigurationDict]]
    monitoring_configuration: NotRequired[EmrServerlessMonitoringConfigurationDict]
    disk_encryption_configuration: NotRequired[DiskEncryptionConfigurationDict]
