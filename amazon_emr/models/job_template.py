from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .job_template_data import JobTemplateData, JobTemplateDataDict


class JobTemplate(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the job template."""

    id: Optional[str] = UNSET
    """The ID of the job template."""

    arn: Optional[str] = UNSET
    """The ARN of the job template."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time when the job template was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the job template."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to the job template."""

    job_template_data: JobTemplateData = Field(alias="jobTemplateData")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The KMS key ARN used to encrypt the job template."""

    decryption_error: Optional[str] = Field(default=UNSET, alias="decryptionError")
    """The error message in case the decryption of job template fails."""


class JobTemplateDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    job_template_data: JobTemplateDataDict
    kms_key_arn: NotRequired[str]
    decryption_error: NotRequired[str]
