from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HadoopStepConfig(SdkBaseModel):
    jar: Optional[str] = Field(default=UNSET, alias="Jar")
    """The path to the JAR file that runs during the step."""

    properties: Optional[dict[str, str]] = Field(default=UNSET, alias="Properties")
    """The list of Java properties that are set when the step runs. You can use these properties to pass key-value pairs
    to your main function."""

    main_class: Optional[str] = Field(default=UNSET, alias="MainClass")
    """The name of the main class in the specified Java file. If not specified, the JAR file should specify a main class
    in its manifest file."""

    args: Optional[list[str]] = Field(default=UNSET, alias="Args")
    """The list of command line arguments to pass to the JAR file's main function for execution."""


class HadoopStepConfigDict(TypedDict):
    jar: NotRequired[str]
    properties: NotRequired[dict[str, str]]
    main_class: NotRequired[str]
    args: NotRequired[list[str]]
