from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonEmrStepApi(str, Enum):
    """The programmable code for the state change reason. Note: Currently, the service provides no code for the state
    change."""

    NONE = "NONE"

    __str__ = str.__str__


CodeAmazonEmrStepApiOrStr: TypeAlias = Annotated[CodeAmazonEmrStepApi | str, open_enum_validator(CodeAmazonEmrStepApi)]
