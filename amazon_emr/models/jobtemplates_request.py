from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_template_data import JobTemplateData, JobTemplateDataDict


class JobtemplatesRequest(SdkBaseModel):
    name: str
    """The specified name of the job template."""

    client_token: str = Field(alias="clientToken")
    """The client token of the job template."""

    job_template_data: JobTemplateData = Field(alias="jobTemplateData")
    tags: Optional[dict[str, str]] = UNSET
    """The tags that are associated with the job template."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The KMS key ARN used to encrypt the job template."""


class JobtemplatesRequestDict(TypedDict):
    name: str
    client_token: str
    job_template_data: JobTemplateDataDict
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
