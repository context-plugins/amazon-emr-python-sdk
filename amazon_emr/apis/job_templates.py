from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_job_template_error import CreateJobTemplateErrorBody, create_job_template_error_mapper
from ..errors.delete_job_template_error import DeleteJobTemplateErrorBody, delete_job_template_error_mapper
from ..errors.describe_job_template_error import DescribeJobTemplateErrorBody, describe_job_template_error_mapper
from ..errors.list_job_templates_error import ListJobTemplatesErrorBody, list_job_templates_error_mapper
from ..models.create_job_template_response import CreateJobTemplateResponse
from ..models.delete_job_template_response import DeleteJobTemplateResponse
from ..models.describe_job_template_response import DescribeJobTemplateResponse
from ..models.jobtemplates_request import JobtemplatesRequest, JobtemplatesRequestDict
from ..models.list_job_templates_response import ListJobTemplatesResponse
from ..server.server import Server


class JobTemplates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobTemplatesWithRawResponse(client, server, auth)

    def create_job_template(
        self,
        *,
        body: JobtemplatesRequest | JobtemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateJobTemplateResponse:
        """Creates a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_job_template(body=body, request_options=request_options))

    def delete_job_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteJobTemplateResponse:
        """Deletes a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_job_template(id_, request_options=request_options))

    def describe_job_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeJobTemplateResponse:
        """Displays detailed information about a specified job template. Job template stores values of StartJobRun API
        request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating
        recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_job_template(id_, request_options=request_options))

    def list_job_templates(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobTemplatesResponse:
        """Lists job templates based on a set of parameters. Job template stores values of StartJobRun API request in a
        template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring
        StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            created_after: The date and time after which the job templates were created.
            created_before: The date and time before which the job templates were created.
            max_results: The maximum number of job templates that can be listed.
            next_token: The token for the next set of job templates to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_job_templates(
                created_after=created_after,
                created_before=created_before,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> JobTemplatesWithRawResponse:
        return self._with_raw_response


class AsyncJobTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobTemplatesWithRawResponse(client, server, auth)

    async def create_job_template(
        self,
        *,
        body: JobtemplatesRequest | JobtemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateJobTemplateResponse:
        """Creates a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_job_template(body=body, request_options=request_options))

    async def delete_job_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteJobTemplateResponse:
        """Deletes a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_job_template(id_, request_options=request_options))

    async def describe_job_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeJobTemplateResponse:
        """Displays detailed information about a specified job template. Job template stores values of StartJobRun API
        request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating
        recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_job_template(id_, request_options=request_options))

    async def list_job_templates(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobTemplatesResponse:
        """Lists job templates based on a set of parameters. Job template stores values of StartJobRun API request in a
        template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring
        StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            created_after: The date and time after which the job templates were created.
            created_before: The date and time before which the job templates were created.
            max_results: The maximum number of job templates that can be listed.
            next_token: The token for the next set of job templates to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_templates(
                created_after=created_after,
                created_before=created_before,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncJobTemplatesWithRawResponse:
        return self._with_raw_response


class JobTemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_job_template(
        self,
        *,
        body: JobtemplatesRequest | JobtemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]:
        """Creates a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobtemplatesRequest | JobtemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateJobTemplateResponse],
            error_mapper=create_job_template_error_mapper,
            request_options=request_options,
        )

    def delete_job_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteJobTemplateResponse, DeleteJobTemplateErrorBody]:
        """Deletes a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteJobTemplateResponse],
            error_mapper=delete_job_template_error_mapper,
            request_options=request_options,
        )

    def describe_job_template(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]:
        """Displays detailed information about a specified job template. Job template stores values of StartJobRun API
        request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating
        recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobTemplateResponse],
            error_mapper=describe_job_template_error_mapper,
            request_options=request_options,
        )

    def list_job_templates(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]:
        """Lists job templates based on a set of parameters. Job template stores values of StartJobRun API request in a
        template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring
        StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            created_after: The date and time after which the job templates were created.
            created_before: The date and time before which the job templates were created.
            max_results: The maximum number of job templates that can be listed.
            next_token: The token for the next set of job templates to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates"),
            query_params=[
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobTemplatesResponse],
            error_mapper=list_job_templates_error_mapper,
            request_options=request_options,
        )


class AsyncJobTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_job_template(
        self,
        *,
        body: JobtemplatesRequest | JobtemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]:
        """Creates a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobtemplatesRequest | JobtemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateJobTemplateResponse],
            error_mapper=create_job_template_error_mapper,
            request_options=request_options,
        )

    async def delete_job_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteJobTemplateResponse, DeleteJobTemplateErrorBody]:
        """Deletes a job template. Job template stores values of StartJobRun API request in a template and can be used
        to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values,
        enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteJobTemplateResponse],
            error_mapper=delete_job_template_error_mapper,
            request_options=request_options,
        )

    async def describe_job_template(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]:
        """Displays detailed information about a specified job template. Job template stores values of StartJobRun API
        request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating
        recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            id_: The ID of the job template that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobTemplateResponse],
            error_mapper=describe_job_template_error_mapper,
            request_options=request_options,
        )

    async def list_job_templates(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]:
        """Lists job templates based on a set of parameters. Job template stores values of StartJobRun API request in a
        template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring
        StartJobRun API request values, enforcing certain values in StartJobRun API request.

        Args:
            created_after: The date and time after which the job templates were created.
            created_before: The date and time before which the job templates were created.
            max_results: The maximum number of job templates that can be listed.
            next_token: The token for the next set of job templates to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/jobtemplates"),
            query_params=[
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobTemplatesResponse],
            error_mapper=list_job_templates_error_mapper,
            request_options=request_options,
        )
