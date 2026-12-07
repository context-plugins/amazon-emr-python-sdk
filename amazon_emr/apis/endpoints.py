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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_managed_endpoint_error import CreateManagedEndpointErrorBody, create_managed_endpoint_error_mapper
from ..errors.delete_managed_endpoint_error import DeleteManagedEndpointErrorBody, delete_managed_endpoint_error_mapper
from ..errors.describe_managed_endpoint_error import (
    DescribeManagedEndpointErrorBody,
    describe_managed_endpoint_error_mapper,
)
from ..errors.get_session_endpoint_error import GetSessionEndpointErrorBody, get_session_endpoint_error_mapper
from ..errors.list_managed_endpoints_error import ListManagedEndpointsErrorBody, list_managed_endpoints_error_mapper
from ..models.create_managed_endpoint_response import CreateManagedEndpointResponse
from ..models.delete_managed_endpoint_response import DeleteManagedEndpointResponse
from ..models.describe_managed_endpoint_response import DescribeManagedEndpointResponse
from ..models.enums.state_list_managed_endpoints import StateListManagedEndpointsOrStr
from ..models.get_session_endpoint_response import GetSessionEndpointResponse
from ..models.list_managed_endpoints_response import ListManagedEndpointsResponse
from ..models.virtualclusters_endpoints_request import (
    VirtualclustersEndpointsRequest,
    VirtualclustersEndpointsRequestDict,
)
from ..server.server import Server


class Endpoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EndpointsWithRawResponse(client, server, auth)

    def create_managed_endpoint(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateManagedEndpointResponse:
        """Creates a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which a managed endpoint is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_managed_endpoint(
                virtual_cluster_id, body=body, request_options=request_options
            ),
        )

    def delete_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteManagedEndpointResponse:
        """Deletes a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: The ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_managed_endpoint(id_, virtual_cluster_id, request_options=request_options)
        )

    def describe_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeManagedEndpointResponse:
        """Displays detailed information about a managed endpoint. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: This output displays ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_managed_endpoint(id_, virtual_cluster_id, request_options=request_options)
        )

    def get_session_endpoint(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSessionEndpointResponse:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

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
            self._with_raw_response.get_session_endpoint(application_id, session_id, request_options=request_options)
        )

    def list_managed_endpoints(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        types: list[str] | None = None,
        states: list[StateListManagedEndpointsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListManagedEndpointsResponse:
        """Lists managed endpoints based on a set of parameters. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster.
            created_before: The date and time before which the endpoints are created.
            created_after: The date and time after which the endpoints are created.
            types: The types of the managed endpoints.
            states: The states of the managed endpoints.
            max_results: The maximum number of managed endpoints that can be listed.
            next_token: The token for the next set of managed endpoints to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_managed_endpoints(
                virtual_cluster_id,
                created_before=created_before,
                created_after=created_after,
                types=types,
                states=states,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> EndpointsWithRawResponse:
        return self._with_raw_response


class AsyncEndpoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEndpointsWithRawResponse(client, server, auth)

    async def create_managed_endpoint(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateManagedEndpointResponse:
        """Creates a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which a managed endpoint is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_managed_endpoint(
                virtual_cluster_id, body=body, request_options=request_options
            ),
        )

    async def delete_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteManagedEndpointResponse:
        """Deletes a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: The ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_managed_endpoint(
                id_, virtual_cluster_id, request_options=request_options
            ),
        )

    async def describe_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeManagedEndpointResponse:
        """Displays detailed information about a managed endpoint. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: This output displays ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_managed_endpoint(
                id_, virtual_cluster_id, request_options=request_options
            ),
        )

    async def get_session_endpoint(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSessionEndpointResponse:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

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
            await self._with_raw_response.get_session_endpoint(
                application_id, session_id, request_options=request_options
            ),
        )

    async def list_managed_endpoints(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        types: list[str] | None = None,
        states: list[StateListManagedEndpointsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListManagedEndpointsResponse:
        """Lists managed endpoints based on a set of parameters. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster.
            created_before: The date and time before which the endpoints are created.
            created_after: The date and time after which the endpoints are created.
            types: The types of the managed endpoints.
            states: The states of the managed endpoints.
            max_results: The maximum number of managed endpoints that can be listed.
            next_token: The token for the next set of managed endpoints to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_managed_endpoints(
                virtual_cluster_id,
                created_before=created_before,
                created_after=created_after,
                types=types,
                states=states,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEndpointsWithRawResponse:
        return self._with_raw_response


class EndpointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_managed_endpoint(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateManagedEndpointResponse, CreateManagedEndpointErrorBody]:
        """Creates a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which a managed endpoint is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/endpoints"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateManagedEndpointResponse],
            error_mapper=create_managed_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteManagedEndpointResponse, DeleteManagedEndpointErrorBody]:
        """Deletes a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: The ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/endpoints/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteManagedEndpointResponse],
            error_mapper=delete_managed_endpoint_error_mapper,
            request_options=request_options,
        )

    def describe_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeManagedEndpointResponse, DescribeManagedEndpointErrorBody]:
        """Displays detailed information about a managed endpoint. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: This output displays ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/endpoints/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeManagedEndpointResponse],
            error_mapper=describe_managed_endpoint_error_mapper,
            request_options=request_options,
        )

    def get_session_endpoint(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionEndpointResponse, GetSessionEndpointErrorBody]:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}/endpoint"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSessionEndpointResponse],
            error_mapper=get_session_endpoint_error_mapper,
            request_options=request_options,
        )

    def list_managed_endpoints(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        types: list[str] | None = None,
        states: list[StateListManagedEndpointsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedEndpointsResponse, ListManagedEndpointsErrorBody]:
        """Lists managed endpoints based on a set of parameters. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster.
            created_before: The date and time before which the endpoints are created.
            created_after: The date and time after which the endpoints are created.
            types: The types of the managed endpoints.
            states: The states of the managed endpoints.
            max_results: The maximum number of managed endpoints that can be listed.
            next_token: The token for the next set of managed endpoints to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/endpoints"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            query_params=[
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[list[str] | None]("types", types),
                param[list[StateListManagedEndpointsOrStr] | None]("states", states),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListManagedEndpointsResponse],
            error_mapper=list_managed_endpoints_error_mapper,
            request_options=request_options,
        )


class AsyncEndpointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_managed_endpoint(
        self,
        virtual_cluster_id: str,
        *,
        body: VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateManagedEndpointResponse, CreateManagedEndpointErrorBody]:
        """Creates a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster for which a managed endpoint is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/endpoints"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateManagedEndpointResponse],
            error_mapper=create_managed_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteManagedEndpointResponse, DeleteManagedEndpointErrorBody]:
        """Deletes a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on
        EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: The ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/endpoints/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteManagedEndpointResponse],
            error_mapper=delete_managed_endpoint_error_mapper,
            request_options=request_options,
        )

    async def describe_managed_endpoint(
        self, id_: str, virtual_cluster_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeManagedEndpointResponse, DescribeManagedEndpointErrorBody]:
        """Displays detailed information about a managed endpoint. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            id_: This output displays ID of the managed endpoint.
            virtual_cluster_id: The ID of the endpoint's virtual cluster.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterId}/endpoints/{id}"
            ),
            path_params=[param[str]("id", id_), param[str]("virtualClusterId", virtual_cluster_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeManagedEndpointResponse],
            error_mapper=describe_managed_endpoint_error_mapper,
            request_options=request_options,
        )

    async def get_session_endpoint(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionEndpointResponse, GetSessionEndpointErrorBody]:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}/endpoint"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSessionEndpointResponse],
            error_mapper=get_session_endpoint_error_mapper,
            request_options=request_options,
        )

    async def list_managed_endpoints(
        self,
        virtual_cluster_id: str,
        *,
        created_before: RFC3339DateTime | None = None,
        created_after: RFC3339DateTime | None = None,
        types: list[str] | None = None,
        states: list[StateListManagedEndpointsOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListManagedEndpointsResponse, ListManagedEndpointsErrorBody]:
        """Lists managed endpoints based on a set of parameters. A managed endpoint is a gateway that connects Amazon
        EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

        Args:
            virtual_cluster_id: The ID of the virtual cluster.
            created_before: The date and time before which the endpoints are created.
            created_after: The date and time after which the endpoints are created.
            types: The types of the managed endpoints.
            states: The states of the managed endpoints.
            max_results: The maximum number of managed endpoints that can be listed.
            next_token: The token for the next set of managed endpoints to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{virtualClusterId}/endpoints"),
            path_params=[param[str]("virtualClusterId", virtual_cluster_id)],
            query_params=[
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[list[str] | None]("types", types),
                param[list[StateListManagedEndpointsOrStr] | None]("states", states),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListManagedEndpointsResponse],
            error_mapper=list_managed_endpoints_error_mapper,
            request_options=request_options,
        )
