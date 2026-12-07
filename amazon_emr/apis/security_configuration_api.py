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
from ..errors.create_security_configuration_amazon_emr_security_configuration_api_error import (
    CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody,
    create_security_configuration_amazon_emr_security_configuration_api_error_mapper,
)
from ..errors.create_security_configuration_error import (
    CreateSecurityConfigurationErrorBody,
    create_security_configuration_error_mapper,
)
from ..errors.delete_security_configuration_amazon_emr_security_configuration_api_error import (
    DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody,
    delete_security_configuration_amazon_emr_security_configuration_api_error_mapper,
)
from ..errors.delete_security_configuration_error import (
    DeleteSecurityConfigurationErrorBody,
    delete_security_configuration_error_mapper,
)
from ..errors.describe_security_configuration_amazon_emr_security_configuration_api_error import (
    DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody,
    describe_security_configuration_amazon_emr_security_configuration_api_error_mapper,
)
from ..errors.describe_security_configuration_error import (
    DescribeSecurityConfigurationErrorBody,
    describe_security_configuration_error_mapper,
)
from ..errors.list_security_configurations_amazon_emr_security_configuration_api_error import (
    ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody,
    list_security_configurations_amazon_emr_security_configuration_api_error_mapper,
)
from ..errors.list_security_configurations_error import (
    ListSecurityConfigurationsErrorBody,
    list_security_configurations_error_mapper,
)
from ..models.create_security_configuration_response import CreateSecurityConfigurationResponse
from ..models.delete_security_configuration_response import DeleteSecurityConfigurationResponse
from ..models.describe_security_configuration_response import DescribeSecurityConfigurationResponse
from ..models.enums.x_amz_target_amazon_emr_security_configuration_api import (
    XAmzTargetAmazonEmrSecurityConfigurationApiOrStr,
)
from ..models.enums.x_amz_target_delete_security_configuration import XAmzTargetDeleteSecurityConfigurationOrStr
from ..models.enums.x_amz_target_describe_security_configuration import XAmzTargetDescribeSecurityConfigurationOrStr
from ..models.enums.x_amz_target_list_security_configurations import XAmzTargetListSecurityConfigurationsOrStr
from ..models.list_security_configurations_response import ListSecurityConfigurationsResponse
from ..models.securityconfigurations_request import SecurityconfigurationsRequest, SecurityconfigurationsRequestDict
from ..server.server import Server


class SecurityConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityConfigurationApiWithRawResponse(client, server, auth)

    def create_security_configuration(
        self,
        x_amz_target: XAmzTargetAmazonEmrSecurityConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a security configuration, which is stored in the service and can be specified when a cluster is
        created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_security_configuration(x_amz_target, request_options=request_options)
        )

    def create_security_configuration_amazon_emr_security_configuration_api(
        self,
        *,
        body: SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSecurityConfigurationResponse:
        """Creates a security configuration. Security configurations in Amazon EMR on EKS are templates for different
        security setups. You can use security configurations to configure the Lake Formation integration setup. You can
        also create a security configuration to re-use a security setup each time you create a virtual cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_security_configuration_amazon_emr_security_configuration_api(
                body=body, request_options=request_options
            ),
        )

    def delete_security_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSecurityConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a security configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_security_configuration(x_amz_target, request_options=request_options)
        )

    def delete_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteSecurityConfigurationResponse:
        """Deletes a security configuration.

        Args:
            id_: The ID of the security configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_security_configuration_amazon_emr_security_configuration_api(
                id_, request_options=request_options
            ),
        )

    def describe_security_configuration(
        self,
        x_amz_target: XAmzTargetDescribeSecurityConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the details of a security configuration by returning the configuration JSON.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_security_configuration(x_amz_target, request_options=request_options)
        )

    def describe_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeSecurityConfigurationResponse:
        """Displays detailed information about a specified security configuration. Security configurations in Amazon EMR
        on EKS are templates for different security setups. You can use security configurations to configure the Lake
        Formation integration setup. You can also create a security configuration to re-use a security setup each time
        you create a virtual cluster.

        Args:
            id_: The ID of the security configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_security_configuration_amazon_emr_security_configuration_api(
                id_, request_options=request_options
            ),
        )

    def list_security_configurations(
        self,
        x_amz_target: XAmzTargetListSecurityConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the security configurations visible to this account, providing their creation dates and times, and
        their names. This call returns a maximum of 50 clusters per call, but returns a marker to track the paging of
        the cluster list across multiple ListSecurityConfigurations calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_security_configurations(x_amz_target, request_options=request_options)
        )

    def list_security_configurations_amazon_emr_security_configuration_api(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSecurityConfigurationsResponse:
        """Lists security configurations based on a set of parameters. Security configurations in Amazon EMR on EKS are
        templates for different security setups. You can use security configurations to configure the Lake Formation
        integration setup. You can also create a security configuration to re-use a security setup each time you create
        a virtual cluster.

        Args:
            created_after: The date and time after which the security configuration was created.
            created_before: The date and time before which the security configuration was created.
            max_results: The maximum number of security configurations the operation can list.
            next_token: The token for the next set of security configurations to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_security_configurations_amazon_emr_security_configuration_api(
                created_after=created_after,
                created_before=created_before,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> SecurityConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncSecurityConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityConfigurationApiWithRawResponse(client, server, auth)

    async def create_security_configuration(
        self,
        x_amz_target: XAmzTargetAmazonEmrSecurityConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a security configuration, which is stored in the service and can be specified when a cluster is
        created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_security_configuration(x_amz_target, request_options=request_options)
        )

    async def create_security_configuration_amazon_emr_security_configuration_api(
        self,
        *,
        body: SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSecurityConfigurationResponse:
        """Creates a security configuration. Security configurations in Amazon EMR on EKS are templates for different
        security setups. You can use security configurations to configure the Lake Formation integration setup. You can
        also create a security configuration to re-use a security setup each time you create a virtual cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_security_configuration_amazon_emr_security_configuration_api(
                body=body, request_options=request_options
            ),
        )

    async def delete_security_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSecurityConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a security configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_security_configuration(x_amz_target, request_options=request_options)
        )

    async def delete_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteSecurityConfigurationResponse:
        """Deletes a security configuration.

        Args:
            id_: The ID of the security configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_security_configuration_amazon_emr_security_configuration_api(
                id_, request_options=request_options
            ),
        )

    async def describe_security_configuration(
        self,
        x_amz_target: XAmzTargetDescribeSecurityConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the details of a security configuration by returning the configuration JSON.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_security_configuration(x_amz_target, request_options=request_options)
        )

    async def describe_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeSecurityConfigurationResponse:
        """Displays detailed information about a specified security configuration. Security configurations in Amazon EMR
        on EKS are templates for different security setups. You can use security configurations to configure the Lake
        Formation integration setup. You can also create a security configuration to re-use a security setup each time
        you create a virtual cluster.

        Args:
            id_: The ID of the security configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException; ValidationException ``error`` is
                ``ResourceNotFoundException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_security_configuration_amazon_emr_security_configuration_api(
                id_, request_options=request_options
            ),
        )

    async def list_security_configurations(
        self,
        x_amz_target: XAmzTargetListSecurityConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the security configurations visible to this account, providing their creation dates and times, and
        their names. This call returns a maximum of 50 clusters per call, but returns a marker to track the paging of
        the cluster list across multiple ListSecurityConfigurations calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_security_configurations(x_amz_target, request_options=request_options)
        )

    async def list_security_configurations_amazon_emr_security_configuration_api(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSecurityConfigurationsResponse:
        """Lists security configurations based on a set of parameters. Security configurations in Amazon EMR on EKS are
        templates for different security setups. You can use security configurations to configure the Lake Formation
        integration setup. You can also create a security configuration to re-use a security setup each time you create
        a virtual cluster.

        Args:
            created_after: The date and time after which the security configuration was created.
            created_before: The date and time before which the security configuration was created.
            max_results: The maximum number of security configurations the operation can list.
            next_token: The token for the next set of security configurations to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_security_configurations_amazon_emr_security_configuration_api(
                created_after=created_after,
                created_before=created_before,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSecurityConfigurationApiWithRawResponse:
        return self._with_raw_response


class SecurityConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_security_configuration(
        self,
        x_amz_target: XAmzTargetAmazonEmrSecurityConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSecurityConfigurationErrorBody]:
        """Creates a security configuration, which is stored in the service and can be specified when a cluster is
        created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreateSecurityConfiguration"),
            headers=[
                param[XAmzTargetAmazonEmrSecurityConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_security_configuration_error_mapper,
            request_options=request_options,
        )

    def create_security_configuration_amazon_emr_security_configuration_api(
        self,
        *,
        body: SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CreateSecurityConfigurationResponse, CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Creates a security configuration. Security configurations in Amazon EMR on EKS are templates for different
        security setups. You can use security configurations to configure the Lake Formation integration setup. You can
        also create a security configuration to re-use a security setup each time you create a virtual cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSecurityConfigurationResponse],
            error_mapper=create_security_configuration_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )

    def delete_security_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSecurityConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSecurityConfigurationErrorBody]:
        """Deletes a security configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DeleteSecurityConfiguration"),
            headers=[
                param[XAmzTargetDeleteSecurityConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_security_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        DeleteSecurityConfigurationResponse, DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Deletes a security configuration.

        Args:
            id_: The ID of the security configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSecurityConfigurationResponse],
            error_mapper=delete_security_configuration_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )

    def describe_security_configuration(
        self,
        x_amz_target: XAmzTargetDescribeSecurityConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSecurityConfigurationErrorBody]:
        """Provides the details of a security configuration by returning the configuration JSON.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeSecurityConfiguration"),
            headers=[
                param[XAmzTargetDescribeSecurityConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_security_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        DescribeSecurityConfigurationResponse, DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Displays detailed information about a specified security configuration. Security configurations in Amazon EMR
        on EKS are templates for different security setups. You can use security configurations to configure the Lake
        Formation integration setup. You can also create a security configuration to re-use a security setup each time
        you create a virtual cluster.

        Args:
            id_: The ID of the security configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSecurityConfigurationResponse],
            error_mapper=describe_security_configuration_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )

    def list_security_configurations(
        self,
        x_amz_target: XAmzTargetListSecurityConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSecurityConfigurationsErrorBody]:
        """Lists all the security configurations visible to this account, providing their creation dates and times, and
        their names. This call returns a maximum of 50 clusters per call, but returns a marker to track the paging of
        the cluster list across multiple ListSecurityConfigurations calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSecurityConfigurations"),
            headers=[
                param[XAmzTargetListSecurityConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_security_configurations_error_mapper,
            request_options=request_options,
        )

    def list_security_configurations_amazon_emr_security_configuration_api(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListSecurityConfigurationsResponse, ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Lists security configurations based on a set of parameters. Security configurations in Amazon EMR on EKS are
        templates for different security setups. You can use security configurations to configure the Lake Formation
        integration setup. You can also create a security configuration to re-use a security setup each time you create
        a virtual cluster.

        Args:
            created_after: The date and time after which the security configuration was created.
            created_before: The date and time before which the security configuration was created.
            max_results: The maximum number of security configurations the operation can list.
            next_token: The token for the next set of security configurations to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations"),
            query_params=[
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSecurityConfigurationsResponse],
            error_mapper=list_security_configurations_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_security_configuration(
        self,
        x_amz_target: XAmzTargetAmazonEmrSecurityConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSecurityConfigurationErrorBody]:
        """Creates a security configuration, which is stored in the service and can be specified when a cluster is
        created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreateSecurityConfiguration"),
            headers=[
                param[XAmzTargetAmazonEmrSecurityConfigurationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_security_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_security_configuration_amazon_emr_security_configuration_api(
        self,
        *,
        body: SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CreateSecurityConfigurationResponse, CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Creates a security configuration. Security configurations in Amazon EMR on EKS are templates for different
        security setups. You can use security configurations to configure the Lake Formation integration setup. You can
        also create a security configuration to re-use a security setup each time you create a virtual cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSecurityConfigurationResponse],
            error_mapper=create_security_configuration_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )

    async def delete_security_configuration(
        self,
        x_amz_target: XAmzTargetDeleteSecurityConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSecurityConfigurationErrorBody]:
        """Deletes a security configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DeleteSecurityConfiguration"),
            headers=[
                param[XAmzTargetDeleteSecurityConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_security_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        DeleteSecurityConfigurationResponse, DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Deletes a security configuration.

        Args:
            id_: The ID of the security configuration to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSecurityConfigurationResponse],
            error_mapper=delete_security_configuration_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )

    async def describe_security_configuration(
        self,
        x_amz_target: XAmzTargetDescribeSecurityConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSecurityConfigurationErrorBody]:
        """Provides the details of a security configuration by returning the configuration JSON.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeSecurityConfiguration"),
            headers=[
                param[XAmzTargetDescribeSecurityConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_security_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_security_configuration_amazon_emr_security_configuration_api(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        DescribeSecurityConfigurationResponse, DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Displays detailed information about a specified security configuration. Security configurations in Amazon EMR
        on EKS are templates for different security setups. You can use security configurations to configure the Lake
        Formation integration setup. You can also create a security configuration to re-use a security setup each time
        you create a virtual cluster.

        Args:
            id_: The ID of the security configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSecurityConfigurationResponse],
            error_mapper=describe_security_configuration_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )

    async def list_security_configurations(
        self,
        x_amz_target: XAmzTargetListSecurityConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSecurityConfigurationsErrorBody]:
        """Lists all the security configurations visible to this account, providing their creation dates and times, and
        their names. This call returns a maximum of 50 clusters per call, but returns a marker to track the paging of
        the cluster list across multiple ListSecurityConfigurations calls.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSecurityConfigurations"),
            headers=[
                param[XAmzTargetListSecurityConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_security_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_security_configurations_amazon_emr_security_configuration_api(
        self,
        *,
        created_after: RFC3339DateTime | None = None,
        created_before: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListSecurityConfigurationsResponse, ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody
    ]:
        """Lists security configurations based on a set of parameters. Security configurations in Amazon EMR on EKS are
        templates for different security setups. You can use security configurations to configure the Lake Formation
        integration setup. You can also create a security configuration to re-use a security setup each time you create
        a virtual cluster.

        Args:
            created_after: The date and time after which the security configuration was created.
            created_before: The date and time before which the security configuration was created.
            max_results: The maximum number of security configurations the operation can list.
            next_token: The token for the next set of security configurations to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_emr_endpoints_api("/securityconfigurations"),
            query_params=[
                param[RFC3339DateTime | None]("createdAfter", created_after),
                param[RFC3339DateTime | None]("createdBefore", created_before),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSecurityConfigurationsResponse],
            error_mapper=list_security_configurations_amazon_emr_security_configuration_api_error_mapper,
            request_options=request_options,
        )
