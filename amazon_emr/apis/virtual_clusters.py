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
from ..errors.create_virtual_cluster_error import CreateVirtualClusterErrorBody, create_virtual_cluster_error_mapper
from ..errors.delete_virtual_cluster_error import DeleteVirtualClusterErrorBody, delete_virtual_cluster_error_mapper
from ..errors.describe_virtual_cluster_error import (
    DescribeVirtualClusterErrorBody,
    describe_virtual_cluster_error_mapper,
)
from ..errors.list_virtual_clusters_error import ListVirtualClustersErrorBody, list_virtual_clusters_error_mapper
from ..errors.update_virtual_cluster_error import UpdateVirtualClusterErrorBody, update_virtual_cluster_error_mapper
from ..models.create_virtual_cluster_response import CreateVirtualClusterResponse
from ..models.delete_virtual_cluster_response import DeleteVirtualClusterResponse
from ..models.describe_virtual_cluster_response import DescribeVirtualClusterResponse
from ..models.enums.container_provider_type import ContainerProviderTypeOrStr
from ..models.enums.state_list_virtual_clusters import StateListVirtualClustersOrStr
from ..models.list_virtual_clusters_response import ListVirtualClustersResponse
from ..models.update_virtual_cluster_response import UpdateVirtualClusterResponse
from ..models.virtualclusters_request import VirtualclustersRequest, VirtualclustersRequestDict
from ..models.virtualclusters_request_update_virtual_cluster import (
    VirtualclustersRequestUpdateVirtualCluster,
    VirtualclustersRequestUpdateVirtualClusterDict,
)
from ..server.server import Server


class VirtualClusters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VirtualClustersWithRawResponse(client, server, auth)

    def create_virtual_cluster(
        self,
        *,
        body: VirtualclustersRequest | VirtualclustersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateVirtualClusterResponse:
        """Creates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EKSRequestThrottledException InternalServerException ResourceNotFoundException;
                ValidationException ``error`` is ``ResourceNotFoundException | EksRequestThrottledException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_virtual_cluster(body=body, request_options=request_options))

    def delete_virtual_cluster(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteVirtualClusterResponse:
        """Deletes a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_virtual_cluster(id_, request_options=request_options))

    def describe_virtual_cluster(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeVirtualClusterResponse:
        """Displays detailed information about a specified virtual cluster. Virtual cluster is a managed entity on
        Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any
        additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            id_: The ID of the virtual cluster that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_virtual_cluster(id_, request_options=request_options))

    def list_virtual_clusters(
        self,
        *,
        container_provider_id: str | None = None,
        container_provider_type: ContainerProviderTypeOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        states: list[StateListVirtualClustersOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        eks_access_entry_integrated: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListVirtualClustersResponse:
        """Lists information about the specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on
        EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional
        resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            container_provider_id: The container provider ID of the virtual cluster.
            container_provider_type: The container provider type of the virtual cluster. Amazon EKS is the only
                supported type as of now.
            created_after: The date and time after which the virtual clusters are created.
            created_before: The date and time before which the virtual clusters are created.
            states: The states of the requested virtual clusters.
            max_results: The maximum number of virtual clusters that can be listed.
            next_token: The token for the next set of virtual clusters to return.
            eks_access_entry_integrated: Optional Boolean that specifies whether the operation should return the virtual
                clusters that have the access entry integration enabled or disabled. If not specified, the operation
                returns all applicable virtual clusters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_virtual_clusters(
                container_provider_id=container_provider_id,
                container_provider_type=container_provider_type,
                created_after=created_after,
                created_before=created_before,
                states=states,
                max_results=max_results,
                next_token=next_token,
                eks_access_entry_integrated=eks_access_entry_integrated,
                request_options=request_options,
            ),
        )

    def update_virtual_cluster(
        self,
        id_: str,
        *,
        body: VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateVirtualClusterResponse:
        """Updates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_virtual_cluster(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> VirtualClustersWithRawResponse:
        return self._with_raw_response


class AsyncVirtualClusters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVirtualClustersWithRawResponse(client, server, auth)

    async def create_virtual_cluster(
        self,
        *,
        body: VirtualclustersRequest | VirtualclustersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateVirtualClusterResponse:
        """Creates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EKSRequestThrottledException InternalServerException ResourceNotFoundException;
                ValidationException ``error`` is ``ResourceNotFoundException | EksRequestThrottledException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_virtual_cluster(body=body, request_options=request_options))

    async def delete_virtual_cluster(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteVirtualClusterResponse:
        """Deletes a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_virtual_cluster(id_, request_options=request_options))

    async def describe_virtual_cluster(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeVirtualClusterResponse:
        """Displays detailed information about a specified virtual cluster. Virtual cluster is a managed entity on
        Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any
        additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            id_: The ID of the virtual cluster that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_virtual_cluster(id_, request_options=request_options))

    async def list_virtual_clusters(
        self,
        *,
        container_provider_id: str | None = None,
        container_provider_type: ContainerProviderTypeOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        states: list[StateListVirtualClustersOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        eks_access_entry_integrated: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVirtualClustersResponse:
        """Lists information about the specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on
        EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional
        resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            container_provider_id: The container provider ID of the virtual cluster.
            container_provider_type: The container provider type of the virtual cluster. Amazon EKS is the only
                supported type as of now.
            created_after: The date and time after which the virtual clusters are created.
            created_before: The date and time before which the virtual clusters are created.
            states: The states of the requested virtual clusters.
            max_results: The maximum number of virtual clusters that can be listed.
            next_token: The token for the next set of virtual clusters to return.
            eks_access_entry_integrated: Optional Boolean that specifies whether the operation should return the virtual
                clusters that have the access entry integration enabled or disabled. If not specified, the operation
                returns all applicable virtual clusters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_virtual_clusters(
                container_provider_id=container_provider_id,
                container_provider_type=container_provider_type,
                created_after=created_after,
                created_before=created_before,
                states=states,
                max_results=max_results,
                next_token=next_token,
                eks_access_entry_integrated=eks_access_entry_integrated,
                request_options=request_options,
            ),
        )

    async def update_virtual_cluster(
        self,
        id_: str,
        *,
        body: VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateVirtualClusterResponse:
        """Updates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_virtual_cluster(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVirtualClustersWithRawResponse:
        return self._with_raw_response


class VirtualClustersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_virtual_cluster(
        self,
        *,
        body: VirtualclustersRequest | VirtualclustersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVirtualClusterResponse, CreateVirtualClusterErrorBody]:
        """Creates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VirtualclustersRequest | VirtualclustersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateVirtualClusterResponse],
            error_mapper=create_virtual_cluster_error_mapper,
            request_options=request_options,
        )

    def delete_virtual_cluster(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVirtualClusterResponse, DeleteVirtualClusterErrorBody]:
        """Deletes a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteVirtualClusterResponse],
            error_mapper=delete_virtual_cluster_error_mapper,
            request_options=request_options,
        )

    def describe_virtual_cluster(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeVirtualClusterResponse, DescribeVirtualClusterErrorBody]:
        """Displays detailed information about a specified virtual cluster. Virtual cluster is a managed entity on
        Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any
        additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            id_: The ID of the virtual cluster that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeVirtualClusterResponse],
            error_mapper=describe_virtual_cluster_error_mapper,
            request_options=request_options,
        )

    def list_virtual_clusters(
        self,
        *,
        container_provider_id: str | None = None,
        container_provider_type: ContainerProviderTypeOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        states: list[StateListVirtualClustersOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        eks_access_entry_integrated: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVirtualClustersResponse, ListVirtualClustersErrorBody]:
        """Lists information about the specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on
        EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional
        resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            container_provider_id: The container provider ID of the virtual cluster.
            container_provider_type: The container provider type of the virtual cluster. Amazon EKS is the only
                supported type as of now.
            created_after: The date and time after which the virtual clusters are created.
            created_before: The date and time before which the virtual clusters are created.
            states: The states of the requested virtual clusters.
            max_results: The maximum number of virtual clusters that can be listed.
            next_token: The token for the next set of virtual clusters to return.
            eks_access_entry_integrated: Optional Boolean that specifies whether the operation should return the virtual
                clusters that have the access entry integration enabled or disabled. If not specified, the operation
                returns all applicable virtual clusters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters"),
            query_params=[
                param[str | None]("containerProviderId", container_provider_id),
                param[ContainerProviderTypeOrStr | None]("containerProviderType", container_provider_type),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[list[StateListVirtualClustersOrStr] | None]("states", states),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("eksAccessEntryIntegrated", eks_access_entry_integrated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVirtualClustersResponse],
            error_mapper=list_virtual_clusters_error_mapper,
            request_options=request_options,
        )

    def update_virtual_cluster(
        self,
        id_: str,
        *,
        body: VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVirtualClusterResponse, UpdateVirtualClusterErrorBody]:
        """Updates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateVirtualClusterResponse],
            error_mapper=update_virtual_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncVirtualClustersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_virtual_cluster(
        self,
        *,
        body: VirtualclustersRequest | VirtualclustersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVirtualClusterResponse, CreateVirtualClusterErrorBody]:
        """Creates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VirtualclustersRequest | VirtualclustersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateVirtualClusterResponse],
            error_mapper=create_virtual_cluster_error_mapper,
            request_options=request_options,
        )

    async def delete_virtual_cluster(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVirtualClusterResponse, DeleteVirtualClusterErrorBody]:
        """Deletes a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster that will be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteVirtualClusterResponse],
            error_mapper=delete_virtual_cluster_error_mapper,
            request_options=request_options,
        )

    async def describe_virtual_cluster(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeVirtualClusterResponse, DescribeVirtualClusterErrorBody]:
        """Displays detailed information about a specified virtual cluster. Virtual cluster is a managed entity on
        Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any
        additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            id_: The ID of the virtual cluster that will be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeVirtualClusterResponse],
            error_mapper=describe_virtual_cluster_error_mapper,
            request_options=request_options,
        )

    async def list_virtual_clusters(
        self,
        *,
        container_provider_id: str | None = None,
        container_provider_type: ContainerProviderTypeOrStr | None = None,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        states: list[StateListVirtualClustersOrStr] | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        eks_access_entry_integrated: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVirtualClustersResponse, ListVirtualClustersErrorBody]:
        """Lists information about the specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on
        EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional
        resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this
        relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your
        requirements.

        Args:
            container_provider_id: The container provider ID of the virtual cluster.
            container_provider_type: The container provider type of the virtual cluster. Amazon EKS is the only
                supported type as of now.
            created_after: The date and time after which the virtual clusters are created.
            created_before: The date and time before which the virtual clusters are created.
            states: The states of the requested virtual clusters.
            max_results: The maximum number of virtual clusters that can be listed.
            next_token: The token for the next set of virtual clusters to return.
            eks_access_entry_integrated: Optional Boolean that specifies whether the operation should return the virtual
                clusters that have the access entry integration enabled or disabled. If not specified, the operation
                returns all applicable virtual clusters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters"),
            query_params=[
                param[str | None]("containerProviderId", container_provider_id),
                param[ContainerProviderTypeOrStr | None]("containerProviderType", container_provider_type),
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[list[StateListVirtualClustersOrStr] | None]("states", states),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("eksAccessEntryIntegrated", eks_access_entry_integrated),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVirtualClustersResponse],
            error_mapper=list_virtual_clusters_error_mapper,
            request_options=request_options,
        )

    async def update_virtual_cluster(
        self,
        id_: str,
        *,
        body: VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVirtualClusterResponse, UpdateVirtualClusterErrorBody]:
        """Updates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update,
        describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single
        virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters
        the same way you model Kubernetes namespaces to meet your requirements.

        Args:
            id_: The ID of the virtual cluster to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_emr_endpoints_api("/virtualclusters/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateVirtualClusterResponse],
            error_mapper=update_virtual_cluster_error_mapper,
            request_options=request_options,
        )
