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
from ..errors.create_studio_session_mapping_error import (
    CreateStudioSessionMappingErrorBody,
    create_studio_session_mapping_error_mapper,
)
from ..errors.delete_studio_session_mapping_error import (
    DeleteStudioSessionMappingErrorBody,
    delete_studio_session_mapping_error_mapper,
)
from ..errors.get_studio_session_mapping_error import (
    GetStudioSessionMappingErrorBody,
    get_studio_session_mapping_error_mapper,
)
from ..errors.list_studio_session_mappings_error import (
    ListStudioSessionMappingsErrorBody,
    list_studio_session_mappings_error_mapper,
)
from ..errors.update_studio_session_mapping_error import (
    UpdateStudioSessionMappingErrorBody,
    update_studio_session_mapping_error_mapper,
)
from ..models.enums.x_amz_target_amazon_emr_studio_session_mapping_api import (
    XAmzTargetAmazonEmrStudioSessionMappingApiOrStr,
)
from ..models.enums.x_amz_target_delete_studio_session_mapping import XAmzTargetDeleteStudioSessionMappingOrStr
from ..models.enums.x_amz_target_get_studio_session_mapping import XAmzTargetGetStudioSessionMappingOrStr
from ..models.enums.x_amz_target_list_studio_session_mappings import XAmzTargetListStudioSessionMappingsOrStr
from ..models.enums.x_amz_target_update_studio_session_mapping import XAmzTargetUpdateStudioSessionMappingOrStr
from ..server.server import Server


class StudioSessionMapping:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StudioSessionMappingWithRawResponse(client, server, auth)

    def create_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetAmazonEmrStudioSessionMappingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Maps a user or group to the Amazon EMR Studio specified by StudioId, and applies a session policy to refine
        Studio permissions for that user or group. Use CreateStudioSessionMapping to assign users to a Studio when you
        use IAM Identity Center authentication. For instructions on how to assign users to a Studio when you use IAM
        authentication, see Assign a user or group to your EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_studio_session_mapping(x_amz_target, request_options=request_options)
        )

    def delete_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetDeleteStudioSessionMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a user or group from an Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_studio_session_mapping(x_amz_target, request_options=request_options)
        )

    def get_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetGetStudioSessionMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Fetches mapping details for the specified Amazon EMR Studio and identity (user or group).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_studio_session_mapping(x_amz_target, request_options=request_options))

    def list_studio_session_mappings(
        self,
        x_amz_target: XAmzTargetListStudioSessionMappingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all user or group session mappings for the Amazon EMR Studio specified by StudioId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_studio_session_mappings(x_amz_target, request_options=request_options)
        )

    def update_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetUpdateStudioSessionMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the session policy attached to the user or group for the specified Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_studio_session_mapping(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StudioSessionMappingWithRawResponse:
        return self._with_raw_response


class AsyncStudioSessionMapping:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStudioSessionMappingWithRawResponse(client, server, auth)

    async def create_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetAmazonEmrStudioSessionMappingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Maps a user or group to the Amazon EMR Studio specified by StudioId, and applies a session policy to refine
        Studio permissions for that user or group. Use CreateStudioSessionMapping to assign users to a Studio when you
        use IAM Identity Center authentication. For instructions on how to assign users to a Studio when you use IAM
        authentication, see Assign a user or group to your EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_studio_session_mapping(x_amz_target, request_options=request_options)
        )

    async def delete_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetDeleteStudioSessionMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a user or group from an Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_studio_session_mapping(x_amz_target, request_options=request_options)
        )

    async def get_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetGetStudioSessionMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Fetches mapping details for the specified Amazon EMR Studio and identity (user or group).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_studio_session_mapping(x_amz_target, request_options=request_options)
        )

    async def list_studio_session_mappings(
        self,
        x_amz_target: XAmzTargetListStudioSessionMappingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all user or group session mappings for the Amazon EMR Studio specified by StudioId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_studio_session_mappings(x_amz_target, request_options=request_options)
        )

    async def update_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetUpdateStudioSessionMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the session policy attached to the user or group for the specified Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_studio_session_mapping(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStudioSessionMappingWithRawResponse:
        return self._with_raw_response


class StudioSessionMappingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetAmazonEmrStudioSessionMappingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStudioSessionMappingErrorBody]:
        """Maps a user or group to the Amazon EMR Studio specified by StudioId, and applies a session policy to refine
        Studio permissions for that user or group. Use CreateStudioSessionMapping to assign users to a Studio when you
        use IAM Identity Center authentication. For instructions on how to assign users to a Studio when you use IAM
        authentication, see Assign a user or group to your EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreateStudioSessionMapping"),
            headers=[
                param[XAmzTargetAmazonEmrStudioSessionMappingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_studio_session_mapping_error_mapper,
            request_options=request_options,
        )

    def delete_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetDeleteStudioSessionMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStudioSessionMappingErrorBody]:
        """Removes a user or group from an Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DeleteStudioSessionMapping"),
            headers=[
                param[XAmzTargetDeleteStudioSessionMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_studio_session_mapping_error_mapper,
            request_options=request_options,
        )

    def get_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetGetStudioSessionMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetStudioSessionMappingErrorBody]:
        """Fetches mapping details for the specified Amazon EMR Studio and identity (user or group).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetStudioSessionMapping"),
            headers=[
                param[XAmzTargetGetStudioSessionMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_studio_session_mapping_error_mapper,
            request_options=request_options,
        )

    def list_studio_session_mappings(
        self,
        x_amz_target: XAmzTargetListStudioSessionMappingsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStudioSessionMappingsErrorBody]:
        """Returns a list of all user or group session mappings for the Amazon EMR Studio specified by StudioId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListStudioSessionMappings"),
            headers=[
                param[XAmzTargetListStudioSessionMappingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_studio_session_mappings_error_mapper,
            request_options=request_options,
        )

    def update_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetUpdateStudioSessionMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStudioSessionMappingErrorBody]:
        """Updates the session policy attached to the user or group for the specified Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#UpdateStudioSessionMapping"),
            headers=[
                param[XAmzTargetUpdateStudioSessionMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_studio_session_mapping_error_mapper,
            request_options=request_options,
        )


class AsyncStudioSessionMappingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetAmazonEmrStudioSessionMappingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateStudioSessionMappingErrorBody]:
        """Maps a user or group to the Amazon EMR Studio specified by StudioId, and applies a session policy to refine
        Studio permissions for that user or group. Use CreateStudioSessionMapping to assign users to a Studio when you
        use IAM Identity Center authentication. For instructions on how to assign users to a Studio when you use IAM
        authentication, see Assign a user or group to your EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreateStudioSessionMapping"),
            headers=[
                param[XAmzTargetAmazonEmrStudioSessionMappingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_studio_session_mapping_error_mapper,
            request_options=request_options,
        )

    async def delete_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetDeleteStudioSessionMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStudioSessionMappingErrorBody]:
        """Removes a user or group from an Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DeleteStudioSessionMapping"),
            headers=[
                param[XAmzTargetDeleteStudioSessionMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_studio_session_mapping_error_mapper,
            request_options=request_options,
        )

    async def get_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetGetStudioSessionMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetStudioSessionMappingErrorBody]:
        """Fetches mapping details for the specified Amazon EMR Studio and identity (user or group).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetStudioSessionMapping"),
            headers=[
                param[XAmzTargetGetStudioSessionMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_studio_session_mapping_error_mapper,
            request_options=request_options,
        )

    async def list_studio_session_mappings(
        self,
        x_amz_target: XAmzTargetListStudioSessionMappingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStudioSessionMappingsErrorBody]:
        """Returns a list of all user or group session mappings for the Amazon EMR Studio specified by StudioId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListStudioSessionMappings"),
            headers=[
                param[XAmzTargetListStudioSessionMappingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_studio_session_mappings_error_mapper,
            request_options=request_options,
        )

    async def update_studio_session_mapping(
        self,
        x_amz_target: XAmzTargetUpdateStudioSessionMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateStudioSessionMappingErrorBody]:
        """Updates the session policy attached to the user or group for the specified Amazon EMR Studio.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#UpdateStudioSessionMapping"),
            headers=[
                param[XAmzTargetUpdateStudioSessionMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_studio_session_mapping_error_mapper,
            request_options=request_options,
        )
