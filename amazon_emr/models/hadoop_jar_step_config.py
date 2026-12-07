from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_value import KeyValue, KeyValueDict


class HadoopJarStepConfig(SdkBaseModel):
    properties: Optional[list[KeyValue]] = Field(default=UNSET, alias="Properties")
    """A list of Java properties that are set when the step runs. You can use these properties to pass key-value pairs
    to your main function."""

    jar: str = Field(alias="Jar")
    """A path to a JAR file run during the step."""

    main_class: Optional[str] = Field(default=UNSET, alias="MainClass")
    """The name of the main class in the specified Java file. If not specified, the JAR file should specify a Main-Class
    in its manifest file."""

    args: Optional[list[str]] = Field(default=UNSET, alias="Args")
    """A list of command line arguments passed to the JAR file's main function when executed."""


class HadoopJarStepConfigDict(TypedDict):
    properties: NotRequired[list[KeyValueDict]]
    jar: str
    main_class: NotRequired[str]
    args: NotRequired[list[str]]
