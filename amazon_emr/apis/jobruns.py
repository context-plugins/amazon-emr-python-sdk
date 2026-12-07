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
from ..errors.cancel_job_run_amazon_emr_jobruns_api_error import (
    CancelJobRunAmazonEmrJobrunsApiErrorBody,
    cancel_job_run_amazon_emr_jobruns_api_error_mapper,
)
from ..errors.cancel_job_run_error import CancelJobRunErrorBody, cancel_job_run_error_mapper
from ..errors.describe_job_run_error import DescribeJobRunErrorBody, describe_job_run_error_mapper
from ..errors.get_job_run_error import GetJobRunErrorBody, get_job_run_error_mapper
from ..errors.list_job_runs_amazon_emr_jobruns_api_error import (
    ListJobRunsAmazonEmrJobrunsApiErrorBody,
    list_job_runs_amazon_emr_jobruns_api_error_mapper,
)
from ..errors.list_job_runs_error import ListJobRunsErrorBody, list_job_runs_error_mapper
from ..errors.start_job_run_amazon_emr_jobruns_api_error import (
    StartJobRunAmazonEmrJobrunsApiErrorBody,
    start_job_run_amazon_emr_jobruns_api_error_mapper,
)
from ..errors.start_job_run_error import StartJobRunErrorBody, start_job_run_error_mapper
from ..models.applications_jobruns_request import ApplicationsJobrunsRequest, ApplicationsJobrunsRequestDict
from ..models.cancel_job_run_response import CancelJobRunResponse
from ..models.describe_job_run_response import DescribeJobRunResponse
from ..models.emr_serverless_cancel_job_run_response import EmrServerlessCancelJobRunResponse
from ..models.emr_serverless_list_job_runs_response import EmrServerlessListJobRunsResponse
from ..models.emr_serverless_start_job_run_response import EmrServerlessStartJobRunResponse
from ..models.enums.state_list_job_runs import StateListJobRunsOrStr
from ..models.get_job_run_response import GetJobRunResponse
from ..models.list_job_runs_response import ListJobRunsResponse
from ..models.start_job_run_response import StartJobRunResponse
from ..models.virtualclusters_jobruns_request import VirtualclustersJobrunsRequest, VirtualclustersJobrunsRequestDict
from ..server.server import Server


class Jobruns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobrunsWithRawResponse(client, server, auth)

    def cancel_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CancelJobRunResponse:
        """Cancels a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run to cancel.
            virtual_cluster_id: The ID of the virtual cluster for which the job run will be canceled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.cancel_job_run(id_, virtual_cluster_id, request_options=request_options))

    def cancel_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        job_run_id: str,
        *,
        shutdown_grace_period_in_seconds: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EmrServerlessCancelJobRunResponse:
        """Cancels a job run.

        Args:
            application_id: The ID of the application on which the job run will be canceled.
            job_run_id: The ID of the job run to cancel.
            shutdown_grace_period_in_seconds: The duration in seconds to wait before forcefully terminating the job
                after cancellation is requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_job_run_amazon_emr_jobruns_api(
                application_id,
                job_run_id,
                shutdown_grace_period_in_seconds=shutdown_grace_period_in_seconds,
                request_options=request_options,
            ),
        )

    def describe_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeJobRunResponse:
        """Displays detailed information about a job run. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run request.
            virtual_cluster_id: The ID of the virtual cluster for which the job run is submitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_job_run(id_, virtual_cluster_id, request_options=request_options)
        )

    def get_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetJobRunResponse:
        """Displays detailed information about a job run.

        Args:
            application_id: The ID of the application on which the job run is submitted.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_job_run(
                application_id, job_run_id, attempt=attempt, request_options=request_options
            ),
        )

    def list_job_runs(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name: str | None = None,
        states: list[StateListJobRunsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobRunsResponse:
        """Lists job runs based on a set of parameters. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which to list the job run.
            created_before: The date and time before which the job runs were submitted.
            created_after: The date and time after which the job runs were submitted.
            name: The name of the job run.
            states: The states of the job run.
            max_results: The maximum number of job runs that can be listed.
            next_token: The token for the next set of job runs to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_job_runs(
                virtual_cluster_id,
                created_before=created_before,
                created_after=created_after,
                name=name,
                states=states,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_job_runs_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        states: list[str] | None = None,
        mode: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EmrServerlessListJobRunsResponse:
        """Lists job runs based on a set of parameters.

        Args:
            application_id: The ID of the application for which to list the job run.
            next_token: The token for the next set of job run results.
            max_results: The maximum number of job runs that can be listed.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            states: An optional filter for job run states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            mode: The mode of the job runs to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``EmrServerlessValidationException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_job_runs_amazon_emr_jobruns_api(
                application_id,
                next_token=next_token,
                max_results=max_results,
                created_at_after=created_at_after,
                created_at_before=created_at_before,
                states=states,
                mode=mode,
                request_options=request_options,
            ),
        )

    def start_job_run(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartJobRunResponse:
        """Starts a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The virtual cluster ID for which the job run request is submitted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_job_run(virtual_cluster_id, body=body, request_options=request_options)
        )

    def start_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        body: ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EmrServerlessStartJobRunResponse:
        """Starts a job run.

        Args:
            application_id: The ID of the application on which to run the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException | ConflictException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_job_run_amazon_emr_jobruns_api(
                application_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> JobrunsWithRawResponse:
        return self._with_raw_response


class AsyncJobruns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobrunsWithRawResponse(client, server, auth)

    async def cancel_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CancelJobRunResponse:
        """Cancels a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run to cancel.
            virtual_cluster_id: The ID of the virtual cluster for which the job run will be canceled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_job_run(id_, virtual_cluster_id, request_options=request_options)
        )

    async def cancel_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        job_run_id: str,
        *,
        shutdown_grace_period_in_seconds: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EmrServerlessCancelJobRunResponse:
        """Cancels a job run.

        Args:
            application_id: The ID of the application on which the job run will be canceled.
            job_run_id: The ID of the job run to cancel.
            shutdown_grace_period_in_seconds: The duration in seconds to wait before forcefully terminating the job
                after cancellation is requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_job_run_amazon_emr_jobruns_api(
                application_id,
                job_run_id,
                shutdown_grace_period_in_seconds=shutdown_grace_period_in_seconds,
                request_options=request_options,
            ),
        )

    async def describe_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeJobRunResponse:
        """Displays detailed information about a job run. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run request.
            virtual_cluster_id: The ID of the virtual cluster for which the job run is submitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_job_run(id_, virtual_cluster_id, request_options=request_options)
        )

    async def get_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetJobRunResponse:
        """Displays detailed information about a job run.

        Args:
            application_id: The ID of the application on which the job run is submitted.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_job_run(
                application_id, job_run_id, attempt=attempt, request_options=request_options
            ),
        )

    async def list_job_runs(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name: str | None = None,
        states: list[StateListJobRunsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobRunsResponse:
        """Lists job runs based on a set of parameters. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which to list the job run.
            created_before: The date and time before which the job runs were submitted.
            created_after: The date and time after which the job runs were submitted.
            name: The name of the job run.
            states: The states of the job run.
            max_results: The maximum number of job runs that can be listed.
            next_token: The token for the next set of job runs to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_runs(
                virtual_cluster_id,
                created_before=created_before,
                created_after=created_after,
                name=name,
                states=states,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_job_runs_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        states: list[str] | None = None,
        mode: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EmrServerlessListJobRunsResponse:
        """Lists job runs based on a set of parameters.

        Args:
            application_id: The ID of the application for which to list the job run.
            next_token: The token for the next set of job run results.
            max_results: The maximum number of job runs that can be listed.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            states: An optional filter for job run states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            mode: The mode of the job runs to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``EmrServerlessValidationException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_runs_amazon_emr_jobruns_api(
                application_id,
                next_token=next_token,
                max_results=max_results,
                created_at_after=created_at_after,
                created_at_before=created_at_before,
                states=states,
                mode=mode,
                request_options=request_options,
            ),
        )

    async def start_job_run(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartJobRunResponse:
        """Starts a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The virtual cluster ID for which the job run request is submitted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_job_run(virtual_cluster_id, body=body, request_options=request_options)
        )

    async def start_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        body: ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EmrServerlessStartJobRunResponse:
        """Starts a job run.

        Args:
            application_id: The ID of the application on which to run the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException | ConflictException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_job_run_amazon_emr_jobruns_api(
                application_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncJobrunsWithRawResponse:
        return self._with_raw_response


class JobrunsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CancelJobRunResponse, CancelJobRunErrorBody]:
        """Cancels a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run to cancel.
            virtual_cluster_id: The ID of the virtual cluster for which the job run will be canceled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/jobruns/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelJobRunResponse],
            error_mapper=cancel_job_run_error_mapper,
            request_options=request_options,
        )

    def cancel_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        job_run_id: str,
        *,
        shutdown_grace_period_in_seconds: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EmrServerlessCancelJobRunResponse, CancelJobRunAmazonEmrJobrunsApiErrorBody]:
        """Cancels a job run.

        Args:
            application_id: The ID of the application on which the job run will be canceled.
            job_run_id: The ID of the job run to cancel.
            shutdown_grace_period_in_seconds: The duration in seconds to wait before forcefully terminating the job
                after cancellation is requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[param[int | None]("shutdownGracePeriodInSeconds", shutdown_grace_period_in_seconds)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EmrServerlessCancelJobRunResponse],
            error_mapper=cancel_job_run_amazon_emr_jobruns_api_error_mapper,
            request_options=request_options,
        )

    def describe_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobRunResponse, DescribeJobRunErrorBody]:
        """Displays detailed information about a job run. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run request.
            virtual_cluster_id: The ID of the virtual cluster for which the job run is submitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/jobruns/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobRunResponse],
            error_mapper=describe_job_run_error_mapper,
            request_options=request_options,
        )

    def get_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetJobRunResponse, GetJobRunErrorBody]:
        """Displays detailed information about a job run.

        Args:
            application_id: The ID of the application on which the job run is submitted.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[param[int | None]("attempt", attempt)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetJobRunResponse],
            error_mapper=get_job_run_error_mapper,
            request_options=request_options,
        )

    def list_job_runs(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name: str | None = None,
        states: list[StateListJobRunsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunsResponse, ListJobRunsErrorBody]:
        """Lists job runs based on a set of parameters. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which to list the job run.
            created_before: The date and time before which the job runs were submitted.
            created_after: The date and time after which the job runs were submitted.
            name: The name of the job run.
            states: The states of the job run.
            max_results: The maximum number of job runs that can be listed.
            next_token: The token for the next set of job runs to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/jobruns"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            query_params=[
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[str | None]("name", name),
                param[list[StateListJobRunsOrStr] | None]("states", states),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobRunsResponse],
            error_mapper=list_job_runs_error_mapper,
            request_options=request_options,
        )

    def list_job_runs_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        states: list[str] | None = None,
        mode: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EmrServerlessListJobRunsResponse, ListJobRunsAmazonEmrJobrunsApiErrorBody]:
        """Lists job runs based on a set of parameters.

        Args:
            application_id: The ID of the application for which to list the job run.
            next_token: The token for the next set of job run results.
            max_results: The maximum number of job runs that can be listed.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            states: An optional filter for job run states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            mode: The mode of the job runs to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[RFC3339DateTime | None]("createdAtAfter", created_at_after),
                param[RFC3339DateTime | None]("createdAtBefore", created_at_before),
                param[list[str] | None]("states", states),
                param[str | None]("mode", mode),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EmrServerlessListJobRunsResponse],
            error_mapper=list_job_runs_amazon_emr_jobruns_api_error_mapper,
            request_options=request_options,
        )

    def start_job_run(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartJobRunResponse, StartJobRunErrorBody]:
        """Starts a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The virtual cluster ID for which the job run request is submitted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/jobruns"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartJobRunResponse],
            error_mapper=start_job_run_error_mapper,
            request_options=request_options,
        )

    def start_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        body: ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EmrServerlessStartJobRunResponse, StartJobRunAmazonEmrJobrunsApiErrorBody]:
        """Starts a job run.

        Args:
            application_id: The ID of the application on which to run the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/jobruns"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EmrServerlessStartJobRunResponse],
            error_mapper=start_job_run_amazon_emr_jobruns_api_error_mapper,
            request_options=request_options,
        )


class AsyncJobrunsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CancelJobRunResponse, CancelJobRunErrorBody]:
        """Cancels a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run to cancel.
            virtual_cluster_id: The ID of the virtual cluster for which the job run will be canceled.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/jobruns/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelJobRunResponse],
            error_mapper=cancel_job_run_error_mapper,
            request_options=request_options,
        )

    async def cancel_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        job_run_id: str,
        *,
        shutdown_grace_period_in_seconds: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EmrServerlessCancelJobRunResponse, CancelJobRunAmazonEmrJobrunsApiErrorBody]:
        """Cancels a job run.

        Args:
            application_id: The ID of the application on which the job run will be canceled.
            job_run_id: The ID of the job run to cancel.
            shutdown_grace_period_in_seconds: The duration in seconds to wait before forcefully terminating the job
                after cancellation is requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[param[int | None]("shutdownGracePeriodInSeconds", shutdown_grace_period_in_seconds)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EmrServerlessCancelJobRunResponse],
            error_mapper=cancel_job_run_amazon_emr_jobruns_api_error_mapper,
            request_options=request_options,
        )

    async def describe_job_run(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeJobRunResponse, DescribeJobRunErrorBody]:
        """Displays detailed information about a job run. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            id_: The ID of the job run request.
            virtual_cluster_id: The ID of the virtual cluster for which the job run is submitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/jobruns/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobRunResponse],
            error_mapper=describe_job_run_error_mapper,
            request_options=request_options,
        )

    async def get_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetJobRunResponse, GetJobRunErrorBody]:
        """Displays detailed information about a job run.

        Args:
            application_id: The ID of the application on which the job run is submitted.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[param[int | None]("attempt", attempt)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetJobRunResponse],
            error_mapper=get_job_run_error_mapper,
            request_options=request_options,
        )

    async def list_job_runs(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        name: str | None = None,
        states: list[StateListJobRunsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunsResponse, ListJobRunsErrorBody]:
        """Lists job runs based on a set of parameters. A job run is a unit of work, such as a Spark jar, PySpark
        script, or SparkSQL query, that you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which to list the job run.
            created_before: The date and time before which the job runs were submitted.
            created_after: The date and time after which the job runs were submitted.
            name: The name of the job run.
            states: The states of the job run.
            max_results: The maximum number of job runs that can be listed.
            next_token: The token for the next set of job runs to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/jobruns"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            query_params=[
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[str | None]("name", name),
                param[list[StateListJobRunsOrStr] | None]("states", states),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobRunsResponse],
            error_mapper=list_job_runs_error_mapper,
            request_options=request_options,
        )

    async def list_job_runs_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        states: list[str] | None = None,
        mode: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EmrServerlessListJobRunsResponse, ListJobRunsAmazonEmrJobrunsApiErrorBody]:
        """Lists job runs based on a set of parameters.

        Args:
            application_id: The ID of the application for which to list the job run.
            next_token: The token for the next set of job run results.
            max_results: The maximum number of job runs that can be listed.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            states: An optional filter for job run states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            mode: The mode of the job runs to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[RFC3339DateTime | None]("createdAtAfter", created_at_after),
                param[RFC3339DateTime | None]("createdAtBefore", created_at_before),
                param[list[str] | None]("states", states),
                param[str | None]("mode", mode),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EmrServerlessListJobRunsResponse],
            error_mapper=list_job_runs_amazon_emr_jobruns_api_error_mapper,
            request_options=request_options,
        )

    async def start_job_run(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartJobRunResponse, StartJobRunErrorBody]:
        """Starts a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that
        you submit to Amazon EMR on EKS.

        Args:
            virtual_cluster_id: The virtual cluster ID for which the job run request is submitted.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/jobruns"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartJobRunResponse],
            error_mapper=start_job_run_error_mapper,
            request_options=request_options,
        )

    async def start_job_run_amazon_emr_jobruns_api(
        self,
        application_id: str,
        *,
        body: ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EmrServerlessStartJobRunResponse, StartJobRunAmazonEmrJobrunsApiErrorBody]:
        """Starts a job run.

        Args:
            application_id: The ID of the application on which to run the job.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/jobruns"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EmrServerlessStartJobRunResponse],
            error_mapper=start_job_run_amazon_emr_jobruns_api_error_mapper,
            request_options=request_options,
        )
