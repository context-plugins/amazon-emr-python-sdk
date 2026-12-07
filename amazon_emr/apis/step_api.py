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
from ..errors.cancel_steps_error import CancelStepsErrorBody, cancel_steps_error_mapper
from ..errors.describe_step_error import DescribeStepErrorBody, describe_step_error_mapper
from ..errors.list_steps_error import ListStepsErrorBody, list_steps_error_mapper
from ..models.enums.x_amz_target_amazon_emr_step_api import XAmzTargetAmazonEmrStepApiOrStr
from ..models.enums.x_amz_target_describe_step import XAmzTargetDescribeStepOrStr
from ..models.enums.x_amz_target_list_steps import XAmzTargetListStepsOrStr
from ..server.server import Server


class StepApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StepApiWithRawResponse(client, server, auth)

    def cancel_steps(
        self, x_amz_target: XAmzTargetAmazonEmrStepApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Cancels a pending step or steps in a running cluster. Available only in Amazon EMR versions 4.8.0 and later,
        excluding version 5.0.0. A maximum of 256 steps are allowed in each CancelSteps request. CancelSteps is
        idempotent but asynchronous; it does not guarantee that a step will be canceled, even if the request is
        successfully submitted. When you use Amazon EMR releases 5.28.0 and later, you can cancel steps that are in a
        PENDING or RUNNING state. In earlier versions of Amazon EMR, you can only cancel steps that are in a PENDING
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_steps(x_amz_target, request_options=request_options))

    def describe_step(
        self, x_amz_target: XAmzTargetDescribeStepOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides more detail about the cluster step.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_step(x_amz_target, request_options=request_options))

    def list_steps(
        self, x_amz_target: XAmzTargetListStepsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides a list of steps for the cluster in reverse order unless you specify stepIds with the request or
        filter by StepStates. You can specify a maximum of 10 stepIDs. The CLI automatically paginates results to return
        a list greater than 50 steps. To return more than 50 steps using the CLI, specify a Marker, which is a
        pagination token that indicates the next set of steps to retrieve.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_steps(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> StepApiWithRawResponse:
        return self._with_raw_response


class AsyncStepApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStepApiWithRawResponse(client, server, auth)

    async def cancel_steps(
        self, x_amz_target: XAmzTargetAmazonEmrStepApiOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Cancels a pending step or steps in a running cluster. Available only in Amazon EMR versions 4.8.0 and later,
        excluding version 5.0.0. A maximum of 256 steps are allowed in each CancelSteps request. CancelSteps is
        idempotent but asynchronous; it does not guarantee that a step will be canceled, even if the request is
        successfully submitted. When you use Amazon EMR releases 5.28.0 and later, you can cancel steps that are in a
        PENDING or RUNNING state. In earlier versions of Amazon EMR, you can only cancel steps that are in a PENDING
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.cancel_steps(x_amz_target, request_options=request_options))

    async def describe_step(
        self, x_amz_target: XAmzTargetDescribeStepOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides more detail about the cluster step.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_step(x_amz_target, request_options=request_options))

    async def list_steps(
        self, x_amz_target: XAmzTargetListStepsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides a list of steps for the cluster in reverse order unless you specify stepIds with the request or
        filter by StepStates. You can specify a maximum of 10 stepIDs. The CLI automatically paginates results to return
        a list greater than 50 steps. To return more than 50 steps using the CLI, specify a Marker, which is a
        pagination token that indicates the next set of steps to retrieve.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_steps(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStepApiWithRawResponse:
        return self._with_raw_response


class StepApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_steps(
        self, x_amz_target: XAmzTargetAmazonEmrStepApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CancelStepsErrorBody]:
        """Cancels a pending step or steps in a running cluster. Available only in Amazon EMR versions 4.8.0 and later,
        excluding version 5.0.0. A maximum of 256 steps are allowed in each CancelSteps request. CancelSteps is
        idempotent but asynchronous; it does not guarantee that a step will be canceled, even if the request is
        successfully submitted. When you use Amazon EMR releases 5.28.0 and later, you can cancel steps that are in a
        PENDING or RUNNING state. In earlier versions of Amazon EMR, you can only cancel steps that are in a PENDING
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CancelSteps"),
            headers=[
                param[XAmzTargetAmazonEmrStepApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_steps_error_mapper,
            request_options=request_options,
        )

    def describe_step(
        self, x_amz_target: XAmzTargetDescribeStepOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeStepErrorBody]:
        """Provides more detail about the cluster step.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeStep"),
            headers=[
                param[XAmzTargetDescribeStepOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_step_error_mapper,
            request_options=request_options,
        )

    def list_steps(
        self, x_amz_target: XAmzTargetListStepsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStepsErrorBody]:
        """Provides a list of steps for the cluster in reverse order unless you specify stepIds with the request or
        filter by StepStates. You can specify a maximum of 10 stepIDs. The CLI automatically paginates results to return
        a list greater than 50 steps. To return more than 50 steps using the CLI, specify a Marker, which is a
        pagination token that indicates the next set of steps to retrieve.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSteps"),
            headers=[
                param[XAmzTargetListStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_steps_error_mapper,
            request_options=request_options,
        )


class AsyncStepApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_steps(
        self, x_amz_target: XAmzTargetAmazonEmrStepApiOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CancelStepsErrorBody]:
        """Cancels a pending step or steps in a running cluster. Available only in Amazon EMR versions 4.8.0 and later,
        excluding version 5.0.0. A maximum of 256 steps are allowed in each CancelSteps request. CancelSteps is
        idempotent but asynchronous; it does not guarantee that a step will be canceled, even if the request is
        successfully submitted. When you use Amazon EMR releases 5.28.0 and later, you can cancel steps that are in a
        PENDING or RUNNING state. In earlier versions of Amazon EMR, you can only cancel steps that are in a PENDING
        state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CancelSteps"),
            headers=[
                param[XAmzTargetAmazonEmrStepApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_steps_error_mapper,
            request_options=request_options,
        )

    async def describe_step(
        self, x_amz_target: XAmzTargetDescribeStepOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeStepErrorBody]:
        """Provides more detail about the cluster step.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeStep"),
            headers=[
                param[XAmzTargetDescribeStepOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_step_error_mapper,
            request_options=request_options,
        )

    async def list_steps(
        self, x_amz_target: XAmzTargetListStepsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStepsErrorBody]:
        """Provides a list of steps for the cluster in reverse order unless you specify stepIds with the request or
        filter by StepStates. You can specify a maximum of 10 stepIDs. The CLI automatically paginates results to return
        a list greater than 50 steps. To return more than 50 steps using the CLI, specify a Marker, which is a
        pagination token that indicates the next set of steps to retrieve.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSteps"),
            headers=[
                param[XAmzTargetListStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_steps_error_mapper,
            request_options=request_options,
        )
