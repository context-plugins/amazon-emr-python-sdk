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
from ..errors.add_instance_fleet_error import AddInstanceFleetErrorBody, add_instance_fleet_error_mapper
from ..errors.list_instance_fleets_error import ListInstanceFleetsErrorBody, list_instance_fleets_error_mapper
from ..errors.modify_instance_fleet_error import ModifyInstanceFleetErrorBody, modify_instance_fleet_error_mapper
from ..models.enums.x_amz_target_amazon_emr_instance_fleet_api import XAmzTargetAmazonEmrInstanceFleetApiOrStr
from ..models.enums.x_amz_target_list_instance_fleets import XAmzTargetListInstanceFleetsOrStr
from ..models.enums.x_amz_target_modify_instance_fleet import XAmzTargetModifyInstanceFleetOrStr
from ..server.server import Server


class InstanceFleetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceFleetApiWithRawResponse(client, server, auth)

    def add_instance_fleet(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceFleetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an instance fleet to a running cluster. The instance fleet configuration is available only in Amazon EMR
        releases 4.8.0 and later, excluding 5.0.x.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_instance_fleet(x_amz_target, request_options=request_options))

    def list_instance_fleets(
        self, x_amz_target: XAmzTargetListInstanceFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all available details about the instance fleets in a cluster. The instance fleet configuration is
        available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_instance_fleets(x_amz_target, request_options=request_options))

    def modify_instance_fleet(
        self, x_amz_target: XAmzTargetModifyInstanceFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the target On-Demand and target Spot capacities for the instance fleet with the specified
        InstanceFleetID within the cluster specified using ClusterID. The call either succeeds or fails atomically. The
        instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_instance_fleet(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceFleetApiWithRawResponse:
        return self._with_raw_response


class AsyncInstanceFleetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceFleetApiWithRawResponse(client, server, auth)

    async def add_instance_fleet(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceFleetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an instance fleet to a running cluster. The instance fleet configuration is available only in Amazon EMR
        releases 4.8.0 and later, excluding 5.0.x.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_instance_fleet(x_amz_target, request_options=request_options))

    async def list_instance_fleets(
        self,
        x_amz_target: XAmzTargetListInstanceFleetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all available details about the instance fleets in a cluster. The instance fleet configuration is
        available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_instance_fleets(x_amz_target, request_options=request_options))

    async def modify_instance_fleet(
        self,
        x_amz_target: XAmzTargetModifyInstanceFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the target On-Demand and target Spot capacities for the instance fleet with the specified
        InstanceFleetID within the cluster specified using ClusterID. The call either succeeds or fails atomically. The
        instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_instance_fleet(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncInstanceFleetApiWithRawResponse:
        return self._with_raw_response


class InstanceFleetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_instance_fleet(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceFleetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddInstanceFleetErrorBody]:
        """Adds an instance fleet to a running cluster. The instance fleet configuration is available only in Amazon EMR
        releases 4.8.0 and later, excluding 5.0.x.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddInstanceFleet"),
            headers=[
                param[XAmzTargetAmazonEmrInstanceFleetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_instance_fleet_error_mapper,
            request_options=request_options,
        )

    def list_instance_fleets(
        self, x_amz_target: XAmzTargetListInstanceFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstanceFleetsErrorBody]:
        """Lists all available details about the instance fleets in a cluster. The instance fleet configuration is
        available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListInstanceFleets"),
            headers=[
                param[XAmzTargetListInstanceFleetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instance_fleets_error_mapper,
            request_options=request_options,
        )

    def modify_instance_fleet(
        self, x_amz_target: XAmzTargetModifyInstanceFleetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyInstanceFleetErrorBody]:
        """Modifies the target On-Demand and target Spot capacities for the instance fleet with the specified
        InstanceFleetID within the cluster specified using ClusterID. The call either succeeds or fails atomically. The
        instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ModifyInstanceFleet"),
            headers=[
                param[XAmzTargetModifyInstanceFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_instance_fleet_error_mapper,
            request_options=request_options,
        )


class AsyncInstanceFleetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_instance_fleet(
        self,
        x_amz_target: XAmzTargetAmazonEmrInstanceFleetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddInstanceFleetErrorBody]:
        """Adds an instance fleet to a running cluster. The instance fleet configuration is available only in Amazon EMR
        releases 4.8.0 and later, excluding 5.0.x.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddInstanceFleet"),
            headers=[
                param[XAmzTargetAmazonEmrInstanceFleetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_instance_fleet_error_mapper,
            request_options=request_options,
        )

    async def list_instance_fleets(
        self,
        x_amz_target: XAmzTargetListInstanceFleetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInstanceFleetsErrorBody]:
        """Lists all available details about the instance fleets in a cluster. The instance fleet configuration is
        available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListInstanceFleets"),
            headers=[
                param[XAmzTargetListInstanceFleetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instance_fleets_error_mapper,
            request_options=request_options,
        )

    async def modify_instance_fleet(
        self,
        x_amz_target: XAmzTargetModifyInstanceFleetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyInstanceFleetErrorBody]:
        """Modifies the target On-Demand and target Spot capacities for the instance fleet with the specified
        InstanceFleetID within the cluster specified using ClusterID. The call either succeeds or fails atomically. The
        instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ModifyInstanceFleet"),
            headers=[
                param[XAmzTargetModifyInstanceFleetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_instance_fleet_error_mapper,
            request_options=request_options,
        )
