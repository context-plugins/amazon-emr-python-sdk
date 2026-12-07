from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonEmrInstanceGroupApi(str, Enum):
    """The code indicating the reason for the change in status.USER_REQUEST indicates that the scaling policy status was
    changed by a user. PROVISION_FAILURE indicates that the status change was because the policy failed to provision.
    CLEANUP_FAILURE indicates an error."""

    USER_REQUEST = "USER_REQUEST"
    PROVISION_FAILURE = "PROVISION_FAILURE"
    CLEANUP_FAILURE = "CLEANUP_FAILURE"

    __str__ = str.__str__


CodeAmazonEmrInstanceGroupApiOrStr: TypeAlias = Annotated[
    CodeAmazonEmrInstanceGroupApi | str, open_enum_validator(CodeAmazonEmrInstanceGroupApi)
]
