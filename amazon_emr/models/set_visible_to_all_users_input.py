from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SetVisibleToAllUsersInput(SdkBaseModel):
    job_flow_ids: list[str] = Field(alias="JobFlowIds")
    """The unique identifier of the job flow (cluster)."""

    visible_to_all_users: bool = Field(alias="VisibleToAllUsers")
    """A value of true indicates that an IAM principal in the Amazon Web Services account can perform Amazon EMR actions
    on the cluster that the IAM policies attached to the principal allow. A value of false indicates that only the IAM
    principal that created the cluster and the Amazon Web Services root user can perform Amazon EMR actions on the
    cluster."""


class SetVisibleToAllUsersInputDict(TypedDict):
    job_flow_ids: list[str]
    visible_to_all_users: bool
