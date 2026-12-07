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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_session_amazon_emr_session_api_error import (
    GetSessionAmazonEmrSessionApiErrorBody,
    get_session_amazon_emr_session_api_error_mapper,
)
from ..errors.get_session_error import GetSessionErrorBody, get_session_error_mapper
from ..errors.list_sessions_amazon_emr_session_api_error import (
    ListSessionsAmazonEmrSessionApiErrorBody,
    list_sessions_amazon_emr_session_api_error_mapper,
)
from ..errors.list_sessions_error import ListSessionsErrorBody, list_sessions_error_mapper
from ..errors.start_session_amazon_emr_session_api_error import (
    StartSessionAmazonEmrSessionApiErrorBody,
    start_session_amazon_emr_session_api_error_mapper,
)
from ..errors.start_session_error import StartSessionErrorBody, start_session_error_mapper
from ..errors.terminate_session2_error import TerminateSession2ErrorBody, terminate_session2_error_mapper
from ..models.applications_sessions_request import ApplicationsSessionsRequest, ApplicationsSessionsRequestDict
from ..models.enums.x_amz_target_amazon_emr_session_api import XAmzTargetAmazonEmrSessionApiOrStr
from ..models.enums.x_amz_target_list_sessions import XAmzTargetListSessionsOrStr
from ..models.enums.x_amz_target_start_session import XAmzTargetStartSessionOrStr
from ..models.get_session_response import GetSessionResponse
from ..models.list_sessions_response import ListSessionsResponse
from ..models.start_session_response import StartSessionResponse
from ..models.terminate_session_response import TerminateSessionResponse
from ..server.server import Server


class SessionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SessionApiWithRawResponse(client, server, auth)

    def get_session(
        self, x_amz_target: XAmzTargetAmazonEmrSessionApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns detailed information about a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_session(x_amz_target, request_options=request_options))

    def get_session_amazon_emr_session_api(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSessionResponse:
        """Displays detailed information about a session.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_session_amazon_emr_session_api(
                application_id, session_id, request_options=request_options
            ),
        )

    def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the sessions on a cluster. You can filter the results by session state. Newer sessions are returned
        first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_sessions(x_amz_target, request_options=request_options))

    def list_sessions_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSessionsResponse:
        """Lists sessions for the specified application. You can filter sessions by state and creation time.

        Args:
            application_id: The ID of the application to list sessions for.
            next_token: The token for the next set of session results.
            max_results: The maximum number of sessions to return in each page of results.
            states: An optional filter for session states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_sessions_amazon_emr_session_api(
                application_id,
                next_token=next_token,
                max_results=max_results,
                states=states,
                created_at_after=created_at_after,
                created_at_before=created_at_before,
                request_options=request_options,
            ),
        )

    def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates and starts a new Spark Connect session on the specified cluster. The cluster must be in the RUNNING
        or WAITING state and have sessions enabled. This operation is supported in Amazon EMR Spark 8.0.0 and later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_session(x_amz_target, request_options=request_options))

    def start_session_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        body: ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartSessionResponse:
        """Creates and starts a new session on the specified application. The application must be in the STARTED state
        or have AutoStart enabled, and have interactive sessions enabled. This operation is supported for EMR release
        7.13.0 and later.

        Args:
            application_id: The ID of the application on which to start the session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``EmrServerlessValidationException | ServiceQuotaExceededException |
                EmrServerlessResourceNotFoundException | ConflictException | EmrServerlessInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.start_session_amazon_emr_session_api(
                application_id, body=body, request_options=request_options
            ),
        )

    def terminate_session2(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TerminateSessionResponse:
        """Terminates the specified session. After you terminate a session, it enters the TERMINATING state and then the
        TERMINATED state. You can still access the Spark History Server for a terminated session through the
        GetResourceDashboard operation.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session to terminate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.terminate_session2(application_id, session_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SessionApiWithRawResponse:
        return self._with_raw_response


class AsyncSessionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSessionApiWithRawResponse(client, server, auth)

    async def get_session(
        self,
        x_amz_target: XAmzTargetAmazonEmrSessionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_session(x_amz_target, request_options=request_options))

    async def get_session_amazon_emr_session_api(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSessionResponse:
        """Displays detailed information about a session.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_session_amazon_emr_session_api(
                application_id, session_id, request_options=request_options
            ),
        )

    async def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the sessions on a cluster. You can filter the results by session state. Newer sessions are returned
        first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_sessions(x_amz_target, request_options=request_options))

    async def list_sessions_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSessionsResponse:
        """Lists sessions for the specified application. You can filter sessions by state and creation time.

        Args:
            application_id: The ID of the application to list sessions for.
            next_token: The token for the next set of session results.
            max_results: The maximum number of sessions to return in each page of results.
            states: An optional filter for session states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sessions_amazon_emr_session_api(
                application_id,
                next_token=next_token,
                max_results=max_results,
                states=states,
                created_at_after=created_at_after,
                created_at_before=created_at_before,
                request_options=request_options,
            ),
        )

    async def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates and starts a new Spark Connect session on the specified cluster. The cluster must be in the RUNNING
        or WAITING state and have sessions enabled. This operation is supported in Amazon EMR Spark 8.0.0 and later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_session(x_amz_target, request_options=request_options))

    async def start_session_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        body: ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartSessionResponse:
        """Creates and starts a new session on the specified application. The application must be in the STARTED state
        or have AutoStart enabled, and have interactive sessions enabled. This operation is supported for EMR release
        7.13.0 and later.

        Args:
            application_id: The ID of the application on which to start the session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``EmrServerlessValidationException | ServiceQuotaExceededException |
                EmrServerlessResourceNotFoundException | ConflictException | EmrServerlessInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_session_amazon_emr_session_api(
                application_id, body=body, request_options=request_options
            ),
        )

    async def terminate_session2(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TerminateSessionResponse:
        """Terminates the specified session. After you terminate a session, it enters the TERMINATING state and then the
        TERMINATED state. You can still access the Spark History Server for a terminated session through the
        GetResourceDashboard operation.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session to terminate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.terminate_session2(
                application_id, session_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSessionApiWithRawResponse:
        return self._with_raw_response


class SessionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_session(
        self, x_amz_target: XAmzTargetAmazonEmrSessionApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSessionErrorBody]:
        """Returns detailed information about a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetSession"),
            headers=[
                param[XAmzTargetAmazonEmrSessionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    def get_session_amazon_emr_session_api(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionResponse, GetSessionAmazonEmrSessionApiErrorBody]:
        """Displays detailed information about a session.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSessionResponse],
            error_mapper=get_session_amazon_emr_session_api_error_mapper,
            request_options=request_options,
        )

    def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSessionsErrorBody]:
        """Lists the sessions on a cluster. You can filter the results by session state. Newer sessions are returned
        first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSessions"),
            headers=[
                param[XAmzTargetListSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    def list_sessions_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsResponse, ListSessionsAmazonEmrSessionApiErrorBody]:
        """Lists sessions for the specified application. You can filter sessions by state and creation time.

        Args:
            application_id: The ID of the application to list sessions for.
            next_token: The token for the next set of session results.
            max_results: The maximum number of sessions to return in each page of results.
            states: An optional filter for session states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("states", states),
                param[RFC3339DateTime | None]("createdAtAfter", created_at_after),
                param[RFC3339DateTime | None]("createdAtBefore", created_at_before),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSessionsResponse],
            error_mapper=list_sessions_amazon_emr_session_api_error_mapper,
            request_options=request_options,
        )

    def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartSessionErrorBody]:
        """Creates and starts a new Spark Connect session on the specified cluster. The cluster must be in the RUNNING
        or WAITING state and have sessions enabled. This operation is supported in Amazon EMR Spark 8.0.0 and later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#StartSession"),
            headers=[
                param[XAmzTargetStartSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_session_error_mapper,
            request_options=request_options,
        )

    def start_session_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        body: ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSessionResponse, StartSessionAmazonEmrSessionApiErrorBody]:
        """Creates and starts a new session on the specified application. The application must be in the STARTED state
        or have AutoStart enabled, and have interactive sessions enabled. This operation is supported for EMR release
        7.13.0 and later.

        Args:
            application_id: The ID of the application on which to start the session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/sessions"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartSessionResponse],
            error_mapper=start_session_amazon_emr_session_api_error_mapper,
            request_options=request_options,
        )

    def terminate_session2(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TerminateSessionResponse, TerminateSession2ErrorBody]:
        """Terminates the specified session. After you terminate a session, it enters the TERMINATING state and then the
        TERMINATED state. You can still access the Spark History Server for a terminated session through the
        GetResourceDashboard operation.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session to terminate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TerminateSessionResponse],
            error_mapper=terminate_session2_error_mapper,
            request_options=request_options,
        )


class AsyncSessionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_session(
        self,
        x_amz_target: XAmzTargetAmazonEmrSessionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSessionErrorBody]:
        """Returns detailed information about a session.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetSession"),
            headers=[
                param[XAmzTargetAmazonEmrSessionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_session_error_mapper,
            request_options=request_options,
        )

    async def get_session_amazon_emr_session_api(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionResponse, GetSessionAmazonEmrSessionApiErrorBody]:
        """Displays detailed information about a session.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSessionResponse],
            error_mapper=get_session_amazon_emr_session_api_error_mapper,
            request_options=request_options,
        )

    async def list_sessions(
        self, x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSessionsErrorBody]:
        """Lists the sessions on a cluster. You can filter the results by session state. Newer sessions are returned
        first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSessions"),
            headers=[
                param[XAmzTargetListSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_sessions_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        states: list[str] | None = None,
        created_at_after: RFC3339DateTime | None = None,
        created_at_before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSessionsResponse, ListSessionsAmazonEmrSessionApiErrorBody]:
        """Lists sessions for the specified application. You can filter sessions by state and creation time.

        Args:
            application_id: The ID of the application to list sessions for.
            next_token: The token for the next set of session results.
            max_results: The maximum number of sessions to return in each page of results.
            states: An optional filter for session states. Note that if this filter contains multiple states, the
                resulting list will be grouped by the state.
            created_at_after: The lower bound of the option to filter by creation date and time.
            created_at_before: The upper bound of the option to filter by creation date and time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[list[str] | None]("states", states),
                param[RFC3339DateTime | None]("createdAtAfter", created_at_after),
                param[RFC3339DateTime | None]("createdAtBefore", created_at_before),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSessionsResponse],
            error_mapper=list_sessions_amazon_emr_session_api_error_mapper,
            request_options=request_options,
        )

    async def start_session(
        self, x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartSessionErrorBody]:
        """Creates and starts a new Spark Connect session on the specified cluster. The cluster must be in the RUNNING
        or WAITING state and have sessions enabled. This operation is supported in Amazon EMR Spark 8.0.0 and later.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#StartSession"),
            headers=[
                param[XAmzTargetStartSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_session_error_mapper,
            request_options=request_options,
        )

    async def start_session_amazon_emr_session_api(
        self,
        application_id: str,
        *,
        body: ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSessionResponse, StartSessionAmazonEmrSessionApiErrorBody]:
        """Creates and starts a new session on the specified application. The application must be in the STARTED state
        or have AutoStart enabled, and have interactive sessions enabled. This operation is supported for EMR release
        7.13.0 and later.

        Args:
            application_id: The ID of the application on which to start the session.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/sessions"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartSessionResponse],
            error_mapper=start_session_amazon_emr_session_api_error_mapper,
            request_options=request_options,
        )

    async def terminate_session2(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TerminateSessionResponse, TerminateSession2ErrorBody]:
        """Terminates the specified session. After you terminate a session, it enters the TERMINATING state and then the
        TERMINATED state. You can still access the Spark History Server for a terminated session through the
        GetResourceDashboard operation.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session to terminate.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TerminateSessionResponse],
            error_mapper=terminate_session2_error_mapper,
            request_options=request_options,
        )
