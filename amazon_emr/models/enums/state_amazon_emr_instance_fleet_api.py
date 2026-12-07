from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEmrInstanceFleetApi(str, Enum):
    """A code representing the instance fleet status. PROVISIONING—The instance fleet is provisioning Amazon EC2
    resources and is not yet ready to run jobs. BOOTSTRAPPING—Amazon EC2 instances and other resources have been
    provisioned and the bootstrap actions specified for the instances are underway. RUNNING—Amazon EC2 instances and
    other resources are running. They are either executing jobs or waiting to execute jobs. RESIZING—A resize operation
    is underway. Amazon EC2 instances are either being added or removed. SUSPENDED—A resize operation could not
    complete. Existing Amazon EC2 instances are runn"""

    PROVISIONING = "PROVISIONING"
    BOOTSTRAPPING = "BOOTSTRAPPING"
    RUNNING = "RUNNING"
    RESIZING = "RESIZING"
    RECONFIGURING = "RECONFIGURING"
    SUSPENDED = "SUSPENDED"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"

    __str__ = str.__str__


StateAmazonEmrInstanceFleetApiOrStr: TypeAlias = Annotated[
    StateAmazonEmrInstanceFleetApi | str, open_enum_validator(StateAmazonEmrInstanceFleetApi)
]
