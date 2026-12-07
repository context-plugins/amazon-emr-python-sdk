from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_type_upload_policy import LogTypeUploadPolicyOrStr


class S3LoggingConfiguration(SdkBaseModel):
    log_type_upload_policy: Optional[dict[str, LogTypeUploadPolicyOrStr]] = Field(
        default=UNSET, alias="LogTypeUploadPolicy"
    )
    """A map that specifies the upload policy for each log type. The key is the log type, and the value is the upload
    policy. Valid log types: system-logs: EMR Daemon logs. application-logs: Framework logs from Hadoop, Spark, Hive and
    other applications running on the cluster. persistent-ui-logs: Logs required for persistent application UIs such as
    Spark History Server and Tez UI. Valid upload policies: emr-managed: Standard behavior. Logs are uploaded to S3
    bucket as configured in your LogUri, with certain logs retained by the service for operational support and
    troubleshooting purposes. on-customer"""


class S3LoggingConfigurationDict(TypedDict):
    log_type_upload_policy: NotRequired[dict[str, LogTypeUploadPolicyOrStr]]
