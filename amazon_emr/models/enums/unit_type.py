from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitType(str, Enum):
    """The unit type used for specifying a managed scaling policy."""

    INSTANCE_FLEET_UNITS = "InstanceFleetUnits"
    INSTANCES = "Instances"
    VCPU = "VCPU"

    __str__ = str.__str__


UnitTypeOrStr: TypeAlias = Annotated[UnitType | str, open_enum_validator(UnitType)]
