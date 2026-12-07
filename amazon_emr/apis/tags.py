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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_tags2_error import AddTags2ErrorBody, add_tags2_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.remove_tags2_error import RemoveTags2ErrorBody, remove_tags2_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_add_tags import XAmzTargetAddTagsOrStr
from ..models.enums.x_amz_target_remove_tags import XAmzTargetRemoveTagsOrStr
from ..models.list_tags_for_resource_response import ListTagsForResourceResponse
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def add_tags2(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags2(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists the tags assigned to the resources.

        Args:
            resource_arn: The ARN of tagged resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options))

    def remove_tags2(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags2(x_amz_target, request_options=request_options))

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns tags to resources. A tag is a label that you assign to an Amazon Web Services resource. Each tag
        consists of a key and an optional value, both of which you define. Tags enable you to categorize your Amazon Web
        Services resources by attributes such as purpose, owner, or environment. When you have many resources of the
        same type, you can quickly identify a specific resource based on the tags you've assigned to it. For example,
        you can define a set of tags for your Amazon EMR on EKS clusters to help you track each cluster's owner and
        stack level. We recommend that you devise a consistent set of tag keys for each resource type. You can then
        search and filter the resources based on the tags that you add.

        Args:
            resource_arn: The ARN of resources.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes tags from resources.

        Args:
            resource_arn: The ARN of resources.
            tag_keys: The tag keys of the resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def add_tags2(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags2(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists the tags assigned to the resources.

        Args:
            resource_arn: The ARN of tagged resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options)
        )

    async def remove_tags2(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags2(x_amz_target, request_options=request_options))

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Assigns tags to resources. A tag is a label that you assign to an Amazon Web Services resource. Each tag
        consists of a key and an optional value, both of which you define. Tags enable you to categorize your Amazon Web
        Services resources by attributes such as purpose, owner, or environment. When you have many resources of the
        same type, you can quickly identify a specific resource based on the tags you've assigned to it. For example,
        you can define a set of tags for your Amazon EMR on EKS clusters to help you track each cluster's owner and
        stack level. We recommend that you devise a consistent set of tag keys for each resource type. You can then
        search and filter the resources based on the tags that you add.

        Args:
            resource_arn: The ARN of resources.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes tags from resources.

        Args:
            resource_arn: The ARN of resources.
            tag_keys: The tag keys of the resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags2(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTags2ErrorBody]:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddTags"),
            headers=[
                param[XAmzTargetAddTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags2_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags assigned to the resources.

        Args:
            resource_arn: The ARN of tagged resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def remove_tags2(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTags2ErrorBody]:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags2_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Assigns tags to resources. A tag is a label that you assign to an Amazon Web Services resource. Each tag
        consists of a key and an optional value, both of which you define. Tags enable you to categorize your Amazon Web
        Services resources by attributes such as purpose, owner, or environment. When you have many resources of the
        same type, you can quickly identify a specific resource based on the tags you've assigned to it. For example,
        you can define a set of tags for your Amazon EMR on EKS clusters to help you track each cluster's owner and
        stack level. We recommend that you devise a consistent set of tag keys for each resource type. You can then
        search and filter the resources based on the tags that you add.

        Args:
            resource_arn: The ARN of resources.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes tags from resources.

        Args:
            resource_arn: The ARN of resources.
            tag_keys: The tag keys of the resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags2(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTags2ErrorBody]:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddTags"),
            headers=[
                param[XAmzTargetAddTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags2_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags assigned to the resources.

        Args:
            resource_arn: The ARN of tagged resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def remove_tags2(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTags2ErrorBody]:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags2_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Assigns tags to resources. A tag is a label that you assign to an Amazon Web Services resource. Each tag
        consists of a key and an optional value, both of which you define. Tags enable you to categorize your Amazon Web
        Services resources by attributes such as purpose, owner, or environment. When you have many resources of the
        same type, you can quickly identify a specific resource based on the tags you've assigned to it. For example,
        you can define a set of tags for your Amazon EMR on EKS clusters to help you track each cluster's owner and
        stack level. We recommend that you devise a consistent set of tag keys for each resource type. You can then
        search and filter the resources based on the tags that you add.

        Args:
            resource_arn: The ARN of resources.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes tags from resources.

        Args:
            resource_arn: The ARN of resources.
            tag_keys: The tag keys of the resources.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
