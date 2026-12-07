from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.applications import AsyncApplications
from .apis.auto_termination_policy_api import AsyncAutoTerminationPolicyApi
from .apis.clusters import AsyncClusters
from .apis.endpoints import AsyncEndpoints
from .apis.instance_fleet_api import AsyncInstanceFleetApi
from .apis.instance_group_api import AsyncInstanceGroupApi
from .apis.job_templates import AsyncJobTemplates
from .apis.jobruns import AsyncJobruns
from .apis.managed_scaling_policy_api import AsyncManagedScalingPolicyApi
from .apis.notebook_execution_api import AsyncNotebookExecutionApi
from .apis.operations import AsyncOperations
from .apis.security_configuration_api import AsyncSecurityConfigurationApi
from .apis.session_api import AsyncSessionApi
from .apis.step_api import AsyncStepApi
from .apis.studio_api import AsyncStudioApi
from .apis.studio_session_mapping import AsyncStudioSessionMapping
from .apis.tags import AsyncTags
from .apis.virtual_clusters import AsyncVirtualClusters
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEmrClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonEmrClient(BaseAmazonEmrClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonEmrClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_EMR_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def applications(self) -> AsyncApplications:
        return AsyncApplications(self._raw_client, self._server, self._auth)

    @cached_property
    def auto_termination_policy_api(self) -> AsyncAutoTerminationPolicyApi:
        return AsyncAutoTerminationPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def clusters(self) -> AsyncClusters:
        return AsyncClusters(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoints(self) -> AsyncEndpoints:
        return AsyncEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_fleet_api(self) -> AsyncInstanceFleetApi:
        return AsyncInstanceFleetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_group_api(self) -> AsyncInstanceGroupApi:
        return AsyncInstanceGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def job_templates(self) -> AsyncJobTemplates:
        return AsyncJobTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def jobruns(self) -> AsyncJobruns:
        return AsyncJobruns(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_scaling_policy_api(self) -> AsyncManagedScalingPolicyApi:
        return AsyncManagedScalingPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook_execution_api(self) -> AsyncNotebookExecutionApi:
        return AsyncNotebookExecutionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def security_configuration_api(self) -> AsyncSecurityConfigurationApi:
        return AsyncSecurityConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def session_api(self) -> AsyncSessionApi:
        return AsyncSessionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def step_api(self) -> AsyncStepApi:
        return AsyncStepApi(self._raw_client, self._server, self._auth)

    @cached_property
    def studio_api(self) -> AsyncStudioApi:
        return AsyncStudioApi(self._raw_client, self._server, self._auth)

    @cached_property
    def studio_session_mapping(self) -> AsyncStudioSessionMapping:
        return AsyncStudioSessionMapping(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def virtual_clusters(self) -> AsyncVirtualClusters:
        return AsyncVirtualClusters(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonEmrClient
