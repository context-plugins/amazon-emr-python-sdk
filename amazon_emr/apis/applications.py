from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.get_application_error import GetApplicationErrorBody, get_application_error_mapper
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.applications_request import ApplicationsRequest, ApplicationsRequestDict
from ..models.applications_request_update_application import (
    ApplicationsRequestUpdateApplication,
    ApplicationsRequestUpdateApplicationDict,
)
from ..models.create_application_response import CreateApplicationResponse
from ..models.get_application_response import GetApplicationResponse
from ..models.list_applications_response import ListApplicationsResponse
from ..models.update_application_response import UpdateApplicationResponse
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates an application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException | ConflictException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_application(body=body, request_options=request_options))

    def delete_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an application. An application has to be in a stopped or created state in order to be deleted.

        Args:
            application_id: The ID of the application that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_application(application_id, request_options=request_options))

    def get_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Displays detailed information about a specified application.

        Args:
            application_id: The ID of the application that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_application(application_id, request_options=request_options))

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists applications based on a set of parameters.

        Args:
            next_token: The token for the next set of application results.
            max_results: The maximum number of applications that can be listed.
            states: An optional filter for application states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``EmrServerlessValidationException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_applications(
                next_token=next_token, max_results=max_results, states=states, request_options=request_options
            ),
        )

    def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateApplicationResponse:
        """Updates a specified application. An application has to be in a stopped or created state in order to be
        updated.

        Args:
            application_id: The ID of the application to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_application(application_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates an application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException | ConflictException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_application(body=body, request_options=request_options))

    async def delete_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an application. An application has to be in a stopped or created state in order to be deleted.

        Args:
            application_id: The ID of the application that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_application(application_id, request_options=request_options))

    async def get_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Displays detailed information about a specified application.

        Args:
            application_id: The ID of the application that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_application(application_id, request_options=request_options))

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists applications based on a set of parameters.

        Args:
            next_token: The token for the next set of application results.
            max_results: The maximum number of applications that can be listed.
            states: An optional filter for application states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``EmrServerlessValidationException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_applications(
                next_token=next_token, max_results=max_results, states=states, request_options=request_options
            ),
        )

    async def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateApplicationResponse:
        """Updates a specified application. An application has to be in a stopped or created state in order to be
        updated.

        Args:
            application_id: The ID of the application to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_application(application_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates an application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes an application. An application has to be in a stopped or created state in order to be deleted.

        Args:
            application_id: The ID of the application that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def get_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Displays detailed information about a specified application.

        Args:
            application_id: The ID of the application that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists applications based on a set of parameters.

        Args:
            next_token: The token for the next set of application results.
            max_results: The maximum number of applications that can be listed.
            states: An optional filter for application states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("states", states),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]:
        """Updates a specified application. An application has to be in a stopped or created state in order to be
        updated.

        Args:
            application_id: The ID of the application to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateApplicationResponse],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_application(
        self,
        *,
        body: ApplicationsRequest | ApplicationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates an application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequest | ApplicationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes an application. An application has to be in a stopped or created state in order to be deleted.

        Args:
            application_id: The ID of the application that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def get_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Displays detailed information about a specified application.

        Args:
            application_id: The ID of the application that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists applications based on a set of parameters.

        Args:
            next_token: The token for the next set of application results.
            max_results: The maximum number of applications that can be listed.
            states: An optional filter for application states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("states", states),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        application_id: str,
        *,
        body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]:
        """Updates a specified application. An application has to be in a stopped or created state in order to be
        updated.

        Args:
            application_id: The ID of the application to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/applications/{applicationId}"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateApplicationResponse],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
