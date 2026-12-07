from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class TemplateParameterConfiguration(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of the job template parameter. Allowed values are: ‘STRING’, ‘NUMBER’."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The default value for the job template parameter."""


class TemplateParameterConfigurationDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    default_value: NotRequired[str]
