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
from ..errors.describe_cluster_error import DescribeClusterErrorBody, describe_cluster_error_mapper
from ..errors.list_clusters_error import ListClustersErrorBody, list_clusters_error_mapper
from ..errors.modify_cluster_error import ModifyClusterErrorBody, modify_cluster_error_mapper
from ..errors.run_job_flow_error import RunJobFlowErrorBody, run_job_flow_error_mapper
from ..models.enums.x_amz_target_amazon_emr_clusters_api import XAmzTargetAmazonEmrClustersApiOrStr
from ..models.enums.x_amz_target_list_clusters import XAmzTargetListClustersOrStr
from ..models.enums.x_amz_target_modify_cluster import XAmzTargetModifyClusterOrStr
from ..models.enums.x_amz_target_run_job_flow import XAmzTargetRunJobFlowOrStr
from ..server.server import Server


class Clusters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClustersWithRawResponse(client, server, auth)

    def describe_cluster(
        self, x_amz_target: XAmzTargetAmazonEmrClustersApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides cluster-level details including status, hardware and software configuration, VPC settings, and so
        on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_cluster(x_amz_target, request_options=request_options))

    def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides the status of all clusters visible to this Amazon Web Services account. Allows you to filter the
        list of clusters based on certain criteria; for example, filtering by cluster creation date and time or by
        status. This call returns a maximum of 50 clusters in unsorted order per call, but returns a marker to track the
        paging of the cluster list across multiple ListClusters calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_clusters(x_amz_target, request_options=request_options))

    def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the number of steps that can be executed concurrently for the cluster specified using ClusterID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_cluster(x_amz_target, request_options=request_options))

    def run_job_flow(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.run_job_flow(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ClustersWithRawResponse:
        return self._with_raw_response


class AsyncClusters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClustersWithRawResponse(client, server, auth)

    async def describe_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEmrClustersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides cluster-level details including status, hardware and software configuration, VPC settings, and so
        on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_cluster(x_amz_target, request_options=request_options))

    async def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides the status of all clusters visible to this Amazon Web Services account. Allows you to filter the
        list of clusters based on certain criteria; for example, filtering by cluster creation date and time or by
        status. This call returns a maximum of 50 clusters in unsorted order per call, but returns a marker to track the
        paging of the cluster list across multiple ListClusters calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_clusters(x_amz_target, request_options=request_options))

    async def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies the number of steps that can be executed concurrently for the cluster specified using ClusterID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_cluster(x_amz_target, request_options=request_options))

    async def run_job_flow(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.run_job_flow(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncClustersWithRawResponse:
        return self._with_raw_response


class ClustersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_cluster(
        self, x_amz_target: XAmzTargetAmazonEmrClustersApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeClusterErrorBody]:
        """Provides cluster-level details including status, hardware and software configuration, VPC settings, and so
        on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeCluster"),
            headers=[
                param[XAmzTargetAmazonEmrClustersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cluster_error_mapper,
            request_options=request_options,
        )

    def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListClustersErrorBody]:
        """Provides the status of all clusters visible to this Amazon Web Services account. Allows you to filter the
        list of clusters based on certain criteria; for example, filtering by cluster creation date and time or by
        status. This call returns a maximum of 50 clusters in unsorted order per call, but returns a marker to track the
        paging of the cluster list across multiple ListClusters calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListClusters"),
            headers=[
                param[XAmzTargetListClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyClusterErrorBody]:
        """Modifies the number of steps that can be executed concurrently for the cluster specified using ClusterID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ModifyCluster"),
            headers=[
                param[XAmzTargetModifyClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_cluster_error_mapper,
            request_options=request_options,
        )

    def run_job_flow(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RunJobFlowErrorBody]:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RunJobFlow"),
            headers=[
                param[XAmzTargetRunJobFlowOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=run_job_flow_error_mapper,
            request_options=request_options,
        )


class AsyncClustersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_cluster(
        self,
        x_amz_target: XAmzTargetAmazonEmrClustersApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeClusterErrorBody]:
        """Provides cluster-level details including status, hardware and software configuration, VPC settings, and so
        on.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeCluster"),
            headers=[
                param[XAmzTargetAmazonEmrClustersApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cluster_error_mapper,
            request_options=request_options,
        )

    async def list_clusters(
        self, x_amz_target: XAmzTargetListClustersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListClustersErrorBody]:
        """Provides the status of all clusters visible to this Amazon Web Services account. Allows you to filter the
        list of clusters based on certain criteria; for example, filtering by cluster creation date and time or by
        status. This call returns a maximum of 50 clusters in unsorted order per call, but returns a marker to track the
        paging of the cluster list across multiple ListClusters calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListClusters"),
            headers=[
                param[XAmzTargetListClustersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    async def modify_cluster(
        self, x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ModifyClusterErrorBody]:
        """Modifies the number of steps that can be executed concurrently for the cluster specified using ClusterID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ModifyCluster"),
            headers=[
                param[XAmzTargetModifyClusterOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_cluster_error_mapper,
            request_options=request_options,
        )

    async def run_job_flow(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RunJobFlowErrorBody]:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RunJobFlow"),
            headers=[
                param[XAmzTargetRunJobFlowOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=run_job_flow_error_mapper,
            request_options=request_options,
        )
