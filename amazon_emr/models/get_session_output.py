from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .session import Session, SessionDict


class GetSessionOutput(SdkBaseModel):
    session: Session = Field(alias="Session")


class GetSessionOutputDict(TypedDict):
    session: SessionDict
