from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAutoTerminationPolicy(str, Enum):
    ELASTIC_MAP_REDUCE_PUT_AUTO_TERMINATION_POLICY = "ElasticMapReduce.PutAutoTerminationPolicy"

    __str__ = str.__str__


XAmzTargetPutAutoTerminationPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutAutoTerminationPolicy | str, open_enum_validator(XAmzTargetPutAutoTerminationPolicy)
]
