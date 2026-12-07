from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .worker_resource_config import WorkerResourceConfig, WorkerResourceConfigDict


class InitialCapacityConfig(SdkBaseModel):
    worker_count: int = Field(alias="workerCount")
    """The number of workers in the initial capacity configuration."""

    worker_configuration: Optional[WorkerResourceConfig] = Field(default=UNSET, alias="workerConfiguration")


class InitialCapacityConfigDict(TypedDict):
    worker_count: int
    worker_configuration: NotRequired[WorkerResourceConfigDict]
