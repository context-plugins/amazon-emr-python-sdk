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
from ..errors.create_studio_error import CreateStudioErrorBody, create_studio_error_mapper
from ..errors.delete_studio_error import DeleteStudioErrorBody, delete_studio_error_mapper
from ..errors.describe_studio_error import DescribeStudioErrorBody, describe_studio_error_mapper
from ..errors.list_studios_error import ListStudiosErrorBody, list_studios_error_mapper
from ..errors.update_studio_error import UpdateStudioErrorBody, update_studio_error_mapper
from ..models.enums.x_amz_target_amazon_emr_studio_api import XAmzTargetAmazonEmrStudioApiOrStr
from ..models.enums.x_amz_target_delete_studio import XAmzTargetDeleteStudioOrStr
from ..models.enums.x_amz_target_describe_studio import XAmzTargetDescribeStudioOrStr
from ..models.enums.x_amz_target_list_studios import XAmzTargetListStudiosOrStr
from ..models.enums.x_amz_target_update_studio import XAmzTargetUpdateStudioOrStr
from ..server.server import Server


class StudioApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StudioApiWithRawResponse(client, server, auth)

    def create_studio(
        self, x_amz_target: XAmzTargetAmazonEmrStudioApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_studio(x_amz_target, request_options=request_options))

    def delete_studio(
        self, x_amz_target: XAmzTargetDeleteStudioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes an Amazon EMR Studio from the Studio metadata store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_studio(x_amz_target, request_options=request_options))

    def describe_studio(
        self, x_amz_target: XAmzTargetDescribeStudioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns details for the specified Amazon EMR Studio including ID, Name, VPC, Studio access URL, and so on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_studio(x_amz_target, request_options=request_options))

    def list_studios(
        self, x_amz_target: XAmzTargetListStudiosOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all Amazon EMR Studios associated with the Amazon Web Services account. The list includes
        details such as ID, Studio Access URL, and creation time for each Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_studios(x_amz_target, request_options=request_options))

    def update_studio(
        self, x_amz_target: XAmzTargetUpdateStudioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an Amazon EMR Studio configuration, including attributes such as name, description, and subnets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_studio(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> StudioApiWithRawResponse:
        return self._with_raw_response


class AsyncStudioApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStudioApiWithRawResponse(client, server, auth)

    async def create_studio(
        self,
        x_amz_target: XAmzTargetAmazonEmrStudioApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_studio(x_amz_target, request_options=request_options))

    async def delete_studio(
        self, x_amz_target: XAmzTargetDeleteStudioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes an Amazon EMR Studio from the Studio metadata store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_studio(x_amz_target, request_options=request_options))

    async def describe_studio(
        self, x_amz_target: XAmzTargetDescribeStudioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns details for the specified Amazon EMR Studio including ID, Name, VPC, Studio access URL, and so on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_studio(x_amz_target, request_options=request_options))

    async def list_studios(
        self, x_amz_target: XAmzTargetListStudiosOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all Amazon EMR Studios associated with the Amazon Web Services account. The list includes
        details such as ID, Studio Access URL, and creation time for each Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_studios(x_amz_target, request_options=request_options))

    async def update_studio(
        self, x_amz_target: XAmzTargetUpdateStudioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an Amazon EMR Studio configuration, including attributes such as name, description, and subnets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_studio(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStudioApiWithRawResponse:
        return self._with_raw_response


class StudioApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_studio(
        self, x_amz_target: XAmzTargetAmazonEmrStudioApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateStudioErrorBody]:
        """Creates a new Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreateStudio"),
            headers=[
                param[XAmzTargetAmazonEmrStudioApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_studio_error_mapper,
            request_options=request_options,
        )

    def delete_studio(
        self, x_amz_target: XAmzTargetDeleteStudioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteStudioErrorBody]:
        """Removes an Amazon EMR Studio from the Studio metadata store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DeleteStudio"),
            headers=[
                param[XAmzTargetDeleteStudioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_studio_error_mapper,
            request_options=request_options,
        )

    def describe_studio(
        self, x_amz_target: XAmzTargetDescribeStudioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeStudioErrorBody]:
        """Returns details for the specified Amazon EMR Studio including ID, Name, VPC, Studio access URL, and so on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeStudio"),
            headers=[
                param[XAmzTargetDescribeStudioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_studio_error_mapper,
            request_options=request_options,
        )

    def list_studios(
        self, x_amz_target: XAmzTargetListStudiosOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStudiosErrorBody]:
        """Returns a list of all Amazon EMR Studios associated with the Amazon Web Services account. The list includes
        details such as ID, Studio Access URL, and creation time for each Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListStudios"),
            headers=[
                param[XAmzTargetListStudiosOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_studios_error_mapper,
            request_options=request_options,
        )

    def update_studio(
        self, x_amz_target: XAmzTargetUpdateStudioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateStudioErrorBody]:
        """Updates an Amazon EMR Studio configuration, including attributes such as name, description, and subnets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#UpdateStudio"),
            headers=[
                param[XAmzTargetUpdateStudioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_studio_error_mapper,
            request_options=request_options,
        )


class AsyncStudioApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_studio(
        self,
        x_amz_target: XAmzTargetAmazonEmrStudioApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStudioErrorBody]:
        """Creates a new Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreateStudio"),
            headers=[
                param[XAmzTargetAmazonEmrStudioApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_studio_error_mapper,
            request_options=request_options,
        )

    async def delete_studio(
        self, x_amz_target: XAmzTargetDeleteStudioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteStudioErrorBody]:
        """Removes an Amazon EMR Studio from the Studio metadata store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DeleteStudio"),
            headers=[
                param[XAmzTargetDeleteStudioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_studio_error_mapper,
            request_options=request_options,
        )

    async def describe_studio(
        self, x_amz_target: XAmzTargetDescribeStudioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeStudioErrorBody]:
        """Returns details for the specified Amazon EMR Studio including ID, Name, VPC, Studio access URL, and so on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeStudio"),
            headers=[
                param[XAmzTargetDescribeStudioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_studio_error_mapper,
            request_options=request_options,
        )

    async def list_studios(
        self, x_amz_target: XAmzTargetListStudiosOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStudiosErrorBody]:
        """Returns a list of all Amazon EMR Studios associated with the Amazon Web Services account. The list includes
        details such as ID, Studio Access URL, and creation time for each Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListStudios"),
            headers=[
                param[XAmzTargetListStudiosOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_studios_error_mapper,
            request_options=request_options,
        )

    async def update_studio(
        self, x_amz_target: XAmzTargetUpdateStudioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateStudioErrorBody]:
        """Updates an Amazon EMR Studio configuration, including attributes such as name, description, and subnets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#UpdateStudio"),
            headers=[
                param[XAmzTargetUpdateStudioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_studio_error_mapper,
            request_options=request_options,
        )
