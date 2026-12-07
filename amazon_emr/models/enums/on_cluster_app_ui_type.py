from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnClusterAppUiType(str, Enum):
    """The application UI type associated with the cluster's application user interface presigned URL."""

    SPARK_HISTORY_SERVER = "SparkHistoryServer"
    YARN_TIMELINE_SERVICE = "YarnTimelineService"
    TEZ_UI = "TezUI"
    APPLICATION_MASTER = "ApplicationMaster"
    JOB_HISTORY_SERVER = "JobHistoryServer"
    RESOURCE_MANAGER = "ResourceManager"

    __str__ = str.__str__


OnClusterAppUiTypeOrStr: TypeAlias = Annotated[OnClusterAppUiType | str, open_enum_validator(OnClusterAppUiType)]
