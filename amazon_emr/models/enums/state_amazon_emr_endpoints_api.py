from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEmrEndpointsApi(str, Enum):
    """The state of the endpoint."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    TERMINATED_WITH_ERRORS = "TERMINATED_WITH_ERRORS"

    __str__ = str.__str__


StateAmazonEmrEndpointsApiOrStr: TypeAlias = Annotated[
    StateAmazonEmrEndpointsApi | str, open_enum_validator(StateAmazonEmrEndpointsApi)
]
