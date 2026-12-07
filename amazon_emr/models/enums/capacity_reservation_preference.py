from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityReservationPreference(str, Enum):
    """Indicates the instance's Capacity Reservation preferences. Possible preferences include: open - The instance can
    run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). none
    - The instance avoids running in a Capacity Reservation even if one is available. The instance runs as an On-Demand
    Instance."""

    OPEN = "open"
    NONE = "none"

    __str__ = str.__str__


CapacityReservationPreferenceOrStr: TypeAlias = Annotated[
    CapacityReservationPreference | str, open_enum_validator(CapacityReservationPreference)
]
