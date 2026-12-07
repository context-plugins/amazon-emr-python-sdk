from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.describe_notebook_execution_error import (
    DescribeNotebookExecutionErrorBody,
    describe_notebook_execution_error_mapper,
)
from ..errors.list_notebook_executions_error import (
    ListNotebookExecutionsErrorBody,
    list_notebook_executions_error_mapper,
)
from ..errors.start_notebook_execution_error import (
    StartNotebookExecutionErrorBody,
    start_notebook_execution_error_mapper,
)
from ..errors.stop_notebook_execution_error import StopNotebookExecutionErrorBody, stop_notebook_execution_error_mapper
from ..models.enums.x_amz_target_amazon_emr_notebook_execution_api import XAmzTargetAmazonEmrNotebookExecutionApiOrStr
from ..models.enums.x_amz_target_list_notebook_executions import XAmzTargetListNotebookExecutionsOrStr
from ..models.enums.x_amz_target_start_notebook_execution import XAmzTargetStartNotebookExecutionOrStr
from ..models.enums.x_amz_target_stop_notebook_execution import XAmzTargetStopNotebookExecutionOrStr
from ..server.server import Server


class NotebookExecutionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotebookExecutionApiWithRawResponse(client, server, auth)

    def describe_notebook_execution(
        self,
        x_amz_target: XAmzTargetAmazonEmrNotebookExecutionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details of a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_notebook_execution(x_amz_target, request_options=request_options)
        )

    def list_notebook_executions(
        self,
        x_amz_target: XAmzTargetListNotebookExecutionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides summaries of all notebook executions. You can filter the list based on multiple criteria such as
        status, time range, and editor id. Returns a maximum of 50 notebook executions and a marker to track the paging
        of a longer notebook execution list across multiple ListNotebookExecutions calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_notebook_executions(x_amz_target, request_options=request_options))

    def start_notebook_execution(
        self,
        x_amz_target: XAmzTargetStartNotebookExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_notebook_execution(x_amz_target, request_options=request_options))

    def stop_notebook_execution(
        self, x_amz_target: XAmzTargetStopNotebookExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_notebook_execution(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> NotebookExecutionApiWithRawResponse:
        return self._with_raw_response


class AsyncNotebookExecutionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotebookExecutionApiWithRawResponse(client, server, auth)

    async def describe_notebook_execution(
        self,
        x_amz_target: XAmzTargetAmazonEmrNotebookExecutionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides details of a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_notebook_execution(x_amz_target, request_options=request_options)
        )

    async def list_notebook_executions(
        self,
        x_amz_target: XAmzTargetListNotebookExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides summaries of all notebook executions. You can filter the list based on multiple criteria such as
        status, time range, and editor id. Returns a maximum of 50 notebook executions and a marker to track the paging
        of a longer notebook execution list across multiple ListNotebookExecutions calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_notebook_executions(x_amz_target, request_options=request_options)
        )

    async def start_notebook_execution(
        self,
        x_amz_target: XAmzTargetStartNotebookExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_notebook_execution(x_amz_target, request_options=request_options)
        )

    async def stop_notebook_execution(
        self,
        x_amz_target: XAmzTargetStopNotebookExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_notebook_execution(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncNotebookExecutionApiWithRawResponse:
        return self._with_raw_response


class NotebookExecutionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_notebook_execution(
        self,
        x_amz_target: XAmzTargetAmazonEmrNotebookExecutionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeNotebookExecutionErrorBody]:
        """Provides details of a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeNotebookExecution"),
            headers=[
                param[XAmzTargetAmazonEmrNotebookExecutionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_notebook_execution_error_mapper,
            request_options=request_options,
        )

    def list_notebook_executions(
        self,
        x_amz_target: XAmzTargetListNotebookExecutionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListNotebookExecutionsErrorBody]:
        """Provides summaries of all notebook executions. You can filter the list based on multiple criteria such as
        status, time range, and editor id. Returns a maximum of 50 notebook executions and a marker to track the paging
        of a longer notebook execution list across multiple ListNotebookExecutions calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListNotebookExecutions"),
            headers=[
                param[XAmzTargetListNotebookExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_notebook_executions_error_mapper,
            request_options=request_options,
        )

    def start_notebook_execution(
        self,
        x_amz_target: XAmzTargetStartNotebookExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartNotebookExecutionErrorBody]:
        """Starts a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#StartNotebookExecution"),
            headers=[
                param[XAmzTargetStartNotebookExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_notebook_execution_error_mapper,
            request_options=request_options,
        )

    def stop_notebook_execution(
        self, x_amz_target: XAmzTargetStopNotebookExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopNotebookExecutionErrorBody]:
        """Stops a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#StopNotebookExecution"),
            headers=[
                param[XAmzTargetStopNotebookExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_notebook_execution_error_mapper,
            request_options=request_options,
        )


class AsyncNotebookExecutionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_notebook_execution(
        self,
        x_amz_target: XAmzTargetAmazonEmrNotebookExecutionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeNotebookExecutionErrorBody]:
        """Provides details of a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeNotebookExecution"),
            headers=[
                param[XAmzTargetAmazonEmrNotebookExecutionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_notebook_execution_error_mapper,
            request_options=request_options,
        )

    async def list_notebook_executions(
        self,
        x_amz_target: XAmzTargetListNotebookExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListNotebookExecutionsErrorBody]:
        """Provides summaries of all notebook executions. You can filter the list based on multiple criteria such as
        status, time range, and editor id. Returns a maximum of 50 notebook executions and a marker to track the paging
        of a longer notebook execution list across multiple ListNotebookExecutions calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListNotebookExecutions"),
            headers=[
                param[XAmzTargetListNotebookExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_notebook_executions_error_mapper,
            request_options=request_options,
        )

    async def start_notebook_execution(
        self,
        x_amz_target: XAmzTargetStartNotebookExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartNotebookExecutionErrorBody]:
        """Starts a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#StartNotebookExecution"),
            headers=[
                param[XAmzTargetStartNotebookExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_notebook_execution_error_mapper,
            request_options=request_options,
        )

    async def stop_notebook_execution(
        self,
        x_amz_target: XAmzTargetStopNotebookExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopNotebookExecutionErrorBody]:
        """Stops a notebook execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#StopNotebookExecution"),
            headers=[
                param[XAmzTargetStopNotebookExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_notebook_execution_error_mapper,
            request_options=request_options,
        )
