from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.applications import Applications
from .apis.auto_termination_policy_api import AutoTerminationPolicyApi
from .apis.clusters import Clusters
from .apis.endpoints import Endpoints
from .apis.instance_fleet_api import InstanceFleetApi
from .apis.instance_group_api import InstanceGroupApi
from .apis.job_templates import JobTemplates
from .apis.jobruns import Jobruns
from .apis.managed_scaling_policy_api import ManagedScalingPolicyApi
from .apis.notebook_execution_api import NotebookExecutionApi
from .apis.operations import Operations
from .apis.security_configuration_api import SecurityConfigurationApi
from .apis.session_api import SessionApi
from .apis.step_api import StepApi
from .apis.studio_api import StudioApi
from .apis.studio_session_mapping import StudioSessionMapping
from .apis.tags import Tags
from .apis.virtual_clusters import VirtualClusters
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEmrClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonEmrClient(BaseAmazonEmrClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def applications(self) -> Applications:
        return Applications(self._raw_client, self._server, self._auth)

    @cached_property
    def auto_termination_policy_api(self) -> AutoTerminationPolicyApi:
        return AutoTerminationPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def clusters(self) -> Clusters:
        return Clusters(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoints(self) -> Endpoints:
        return Endpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_fleet_api(self) -> InstanceFleetApi:
        return InstanceFleetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_group_api(self) -> InstanceGroupApi:
        return InstanceGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def job_templates(self) -> JobTemplates:
        return JobTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def jobruns(self) -> Jobruns:
        return Jobruns(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_scaling_policy_api(self) -> ManagedScalingPolicyApi:
        return ManagedScalingPolicyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def notebook_execution_api(self) -> NotebookExecutionApi:
        return NotebookExecutionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def security_configuration_api(self) -> SecurityConfigurationApi:
        return SecurityConfigurationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def session_api(self) -> SessionApi:
        return SessionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def step_api(self) -> StepApi:
        return StepApi(self._raw_client, self._server, self._auth)

    @cached_property
    def studio_api(self) -> StudioApi:
        return StudioApi(self._raw_client, self._server, self._auth)

    @cached_property
    def studio_session_mapping(self) -> StudioSessionMapping:
        return StudioSessionMapping(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def virtual_clusters(self) -> VirtualClusters:
        return VirtualClusters(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonEmrClient
