from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobRunExecutionIamPolicy(SdkBaseModel):
    policy: Optional[str] = UNSET
    """An IAM inline policy to use as an execution IAM policy."""

    policy_arns: Optional[list[str]] = Field(default=UNSET, alias="policyArns")
    """A list of Amazon Resource Names (ARNs) to use as an execution IAM policy."""


class JobRunExecutionIamPolicyDict(TypedDict):
    policy: NotRequired[str]
    policy_arns: NotRequired[list[str]]
