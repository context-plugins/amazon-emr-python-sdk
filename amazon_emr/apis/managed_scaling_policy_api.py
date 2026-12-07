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
from ..models.enums.x_amz_target_amazon_emr_managed_scaling_policy_api import (
    XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr,
)
from ..models.enums.x_amz_target_put_managed_scaling_policy import XAmzTargetPutManagedScalingPolicyOrStr
from ..models.enums.x_amz_target_remove_managed_scaling_policy import XAmzTargetRemoveManagedScalingPolicyOrStr
from ..server.server import Server


class ManagedScalingPolicyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ManagedScalingPolicyApiWithRawResponse(client, server, auth)

    def get_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Fetches the attached managed scaling policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_managed_scaling_policy(x_amz_target, request_options=request_options))

    def put_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetPutManagedScalingPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a managed scaling policy for an Amazon EMR cluster. The managed scaling policy defines the
        limits for resources, such as Amazon EC2 instances that can be added or terminated from a cluster. The policy
        only applies to the core and task nodes. The master node cannot be scaled after initial configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_managed_scaling_policy(x_amz_target, request_options=request_options))

    def remove_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveManagedScalingPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a managed scaling policy from a specified Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_managed_scaling_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ManagedScalingPolicyApiWithRawResponse:
        return self._with_raw_response


class AsyncManagedScalingPolicyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncManagedScalingPolicyApiWithRawResponse(client, server, auth)

    async def get_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Fetches the attached managed scaling policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_managed_scaling_policy(x_amz_target, request_options=request_options)
        )

    async def put_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetPutManagedScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a managed scaling policy for an Amazon EMR cluster. The managed scaling policy defines the
        limits for resources, such as Amazon EC2 instances that can be added or terminated from a cluster. The policy
        only applies to the core and task nodes. The master node cannot be scaled after initial configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_managed_scaling_policy(x_amz_target, request_options=request_options)
        )

    async def remove_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveManagedScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a managed scaling policy from a specified Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_managed_scaling_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncManagedScalingPolicyApiWithRawResponse:
        return self._with_raw_response


class ManagedScalingPolicyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Fetches the attached managed scaling policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetManagedScalingPolicy"),
            headers=[
                param[XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def put_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetPutManagedScalingPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates or updates a managed scaling policy for an Amazon EMR cluster. The managed scaling policy defines the
        limits for resources, such as Amazon EC2 instances that can be added or terminated from a cluster. The policy
        only applies to the core and task nodes. The master node cannot be scaled after initial configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#PutManagedScalingPolicy"),
            headers=[
                param[XAmzTargetPutManagedScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def remove_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveManagedScalingPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes a managed scaling policy from a specified Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveManagedScalingPolicy"),
            headers=[
                param[XAmzTargetRemoveManagedScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncManagedScalingPolicyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Fetches the attached managed scaling policy for an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetManagedScalingPolicy"),
            headers=[
                param[XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def put_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetPutManagedScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates or updates a managed scaling policy for an Amazon EMR cluster. The managed scaling policy defines the
        limits for resources, such as Amazon EC2 instances that can be added or terminated from a cluster. The policy
        only applies to the core and task nodes. The master node cannot be scaled after initial configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#PutManagedScalingPolicy"),
            headers=[
                param[XAmzTargetPutManagedScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def remove_managed_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveManagedScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes a managed scaling policy from a specified Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveManagedScalingPolicy"),
            headers=[
                param[XAmzTargetRemoveManagedScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
