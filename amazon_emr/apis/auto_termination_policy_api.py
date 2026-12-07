from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_put_auto_termination_policy import XAmzTargetPutAutoTerminationPolicyOrStr
from ..models.enums.x_amz_target_remove_auto_termination_policy import XAmzTargetRemoveAutoTerminationPolicyOrStr
from ..server.server import Server


class AutoTerminationPolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutoTerminationPolicyApiWithRawResponse(client, server, auth)

    def get_auto_termination_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the auto-termination policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_auto_termination_policy(x_amz_target, request_options=request_options)
        )

    def put_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetPutAutoTerminationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Auto-termination is supported in Amazon EMR releases 5.30.0 and 6.1.0 and later. For more information, see
        Using an auto-termination policy. Creates or updates an auto-termination policy for an Amazon EMR cluster. An
        auto-termination policy defines the amount of idle time in seconds after which a cluster automatically
        terminates. For alternative cluster termination options, see Control cluster termination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_auto_termination_policy(x_amz_target, request_options=request_options)
        )

    def remove_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoTerminationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an auto-termination policy from an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_auto_termination_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AutoTerminationPolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncAutoTerminationPolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutoTerminationPolicyApiWithRawResponse(client, server, auth)

    async def get_auto_termination_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the auto-termination policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_auto_termination_policy(x_amz_target, request_options=request_options)
        )

    async def put_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetPutAutoTerminationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Auto-termination is supported in Amazon EMR releases 5.30.0 and 6.1.0 and later. For more information, see
        Using an auto-termination policy. Creates or updates an auto-termination policy for an Amazon EMR cluster. An
        auto-termination policy defines the amount of idle time in seconds after which a cluster automatically
        terminates. For alternative cluster termination options, see Control cluster termination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_auto_termination_policy(x_amz_target, request_options=request_options)
        )

    async def remove_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoTerminationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an auto-termination policy from an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_auto_termination_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAutoTerminationPolicyApiWithRawResponse:
        return self._with_raw_response


class AutoTerminationPolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_auto_termination_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Returns the auto-termination policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetAutoTerminationPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def put_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetPutAutoTerminationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Auto-termination is supported in Amazon EMR releases 5.30.0 and 6.1.0 and later. For more information, see
        Using an auto-termination policy. Creates or updates an auto-termination policy for an Amazon EMR cluster. An
        auto-termination policy defines the amount of idle time in seconds after which a cluster automatically
        terminates. For alternative cluster termination options, see Control cluster termination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#PutAutoTerminationPolicy"),
            headers=[
                param[XAmzTargetPutAutoTerminationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def remove_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoTerminationPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes an auto-termination policy from an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveAutoTerminationPolicy"),
            headers=[
                param[XAmzTargetRemoveAutoTerminationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAutoTerminationPolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_auto_termination_policy(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Returns the auto-termination policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetAutoTerminationPolicy"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def put_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetPutAutoTerminationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Auto-termination is supported in Amazon EMR releases 5.30.0 and 6.1.0 and later. For more information, see
        Using an auto-termination policy. Creates or updates an auto-termination policy for an Amazon EMR cluster. An
        auto-termination policy defines the amount of idle time in seconds after which a cluster automatically
        terminates. For alternative cluster termination options, see Control cluster termination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#PutAutoTerminationPolicy"),
            headers=[
                param[XAmzTargetPutAutoTerminationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def remove_auto_termination_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoTerminationPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes an auto-termination policy from an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveAutoTerminationPolicy"),
            headers=[
                param[XAmzTargetRemoveAutoTerminationPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
