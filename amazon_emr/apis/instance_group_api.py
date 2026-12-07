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
from ..errors.add_instance_groups_error import AddInstanceGroupsErrorBody, add_instance_groups_error_mapper
from ..errors.list_instance_groups_error import ListInstanceGroupsErrorBody, list_instance_groups_error_mapper
from ..errors.modify_instance_groups_error import ModifyInstanceGroupsErrorBody, modify_instance_groups_error_mapper
from ..models.enums.x_amz_target_amazon_emr_instance_group_api import XAmzTargetAmazonEmrInstanceGroupApiOrStr
from ..models.enums.x_amz_target_list_instance_groups import XAmzTargetListInstanceGroupsOrStr
from ..models.enums.x_amz_target_modify_instance_groups import XAmzTargetModifyInstanceGroupsOrStr
from ..server.server import Server


class InstanceGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceGroupApiWithRawResponse(client, server, auth)

    def add_instance_groups(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more instance groups to a running cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_instance_groups(x_amz_target, request_options=request_options))

    def list_instance_groups(
        self, x_amz_target: XAmzTargetListInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides all available details about the instance groups in a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_instance_groups(x_amz_target, request_options=request_options))

    def modify_instance_groups(
        self, x_amz_target: XAmzTargetModifyInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """ModifyInstanceGroups modifies the number of nodes and configuration settings of an instance group. The input
        parameters include the new target instance count for the group and the instance group ID. The call will either
        succeed or fail atomically.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_instance_groups(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncInstanceGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceGroupApiWithRawResponse(client, server, auth)

    async def add_instance_groups(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more instance groups to a running cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_instance_groups(x_amz_target, request_options=request_options))

    async def list_instance_groups(
        self,
        x_amz_target: XAmzTargetListInstanceGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides all available details about the instance groups in a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_instance_groups(x_amz_target, request_options=request_options))

    async def modify_instance_groups(
        self,
        x_amz_target: XAmzTargetModifyInstanceGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """ModifyInstanceGroups modifies the number of nodes and configuration settings of an instance group. The input
        parameters include the new target instance count for the group and the instance group ID. The call will either
        succeed or fail atomically.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_instance_groups(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncInstanceGroupApiWithRawResponse:
        return self._with_raw_response


class InstanceGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_instance_groups(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceGroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddInstanceGroupsErrorBody]:
        """Adds one or more instance groups to a running cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddInstanceGroups"),
            headers=[
                param[XAmzTargetAmazonEmrInstanceGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_instance_groups_error_mapper,
            request_options=request_options,
        )

    def list_instance_groups(
        self, x_amz_target: XAmzTargetListInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstanceGroupsErrorBody]:
        """Provides all available details about the instance groups in a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListInstanceGroups"),
            headers=[
                param[XAmzTargetListInstanceGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instance_groups_error_mapper,
            request_options=request_options,
        )

    def modify_instance_groups(
        self, x_amz_target: XAmzTargetModifyInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyInstanceGroupsErrorBody]:
        """ModifyInstanceGroups modifies the number of nodes and configuration settings of an instance group. The input
        parameters include the new target instance count for the group and the instance group ID. The call will either
        succeed or fail atomically.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ModifyInstanceGroups"),
            headers=[
                param[XAmzTargetModifyInstanceGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_instance_groups_error_mapper,
            request_options=request_options,
        )


class AsyncInstanceGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_instance_groups(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceGroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddInstanceGroupsErrorBody]:
        """Adds one or more instance groups to a running cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddInstanceGroups"),
            headers=[
                param[XAmzTargetAmazonEmrInstanceGroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_instance_groups_error_mapper,
            request_options=request_options,
        )

    async def list_instance_groups(
        self,
        x_amz_target: XAmzTargetListInstanceGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceGroupsErrorBody]:
        """Provides all available details about the instance groups in a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListInstanceGroups"),
            headers=[
                param[XAmzTargetListInstanceGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instance_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_instance_groups(
        self,
        x_amz_target: XAmzTargetModifyInstanceGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyInstanceGroupsErrorBody]:
        """ModifyInstanceGroups modifies the number of nodes and configuration settings of an instance group. The input
        parameters include the new target instance count for the group and the instance group ID. The call will either
        succeed or fail atomically.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ModifyInstanceGroups"),
            headers=[
                param[XAmzTargetModifyInstanceGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_instance_groups_error_mapper,
            request_options=request_options,
        )
