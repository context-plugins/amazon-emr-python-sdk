from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogTypeUploadPolicy(str, Enum):
    EMR_MANAGED = "emr-managed"
    ON_CUSTOMER_S3ONLY = "on-customer-s3only"
    DISABLED = "disabled"

    __str__ = str.__str__


LogTypeUploadPolicyOrStr: TypeAlias = Annotated[LogTypeUploadPolicy | str, open_enum_validator(LogTypeUploadPolicy)]
