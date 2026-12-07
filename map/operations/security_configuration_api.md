<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityConfigurationApi — operations

Accessor: `client.security_configuration_api` · Source: `amazon_emr/apis/security_configuration_api.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_configuration_api.create_security_configuration

- **Route**: `POST /#CreateSecurityConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def create_security_configuration(x_amz_target: XAmzTargetAmazonEmrSecurityConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSecurityConfigurationErrorBody]`
- **Error**: `CreateSecurityConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrSecurityConfigurationApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_security_configuration_api.py` |
| `CreateSecurityConfigurationErrorBody` | `amazon_emr/errors/create_security_configuration_error.py` |

### client.security_configuration_api.create_security_configuration_amazon_emr_security_configuration_api

- **Route**: `POST /securityconfigurations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def create_security_configuration_amazon_emr_security_configuration_api(*, body: SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSecurityConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateSecurityConfigurationResponse, CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody]`
- **Error**: `CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityconfigurationsRequest` | `amazon_emr/models/securityconfigurations_request.py` |
| `SecurityconfigurationsRequestDict` | `amazon_emr/models/securityconfigurations_request.py` |
| `CreateSecurityConfigurationResponse` | `amazon_emr/models/create_security_configuration_response.py` |
| `CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody` | `amazon_emr/errors/create_security_configuration_amazon_emr_security_configuration_api_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.security_configuration_api.delete_security_configuration

- **Route**: `POST /#DeleteSecurityConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def delete_security_configuration(x_amz_target: XAmzTargetDeleteSecurityConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSecurityConfigurationErrorBody]`
- **Error**: `DeleteSecurityConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSecurityConfigurationOrStr` | `amazon_emr/models/enums/x_amz_target_delete_security_configuration.py` |
| `DeleteSecurityConfigurationErrorBody` | `amazon_emr/errors/delete_security_configuration_error.py` |

### client.security_configuration_api.delete_security_configuration_amazon_emr_security_configuration_api

- **Route**: `DELETE /securityconfigurations/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def delete_security_configuration_amazon_emr_security_configuration_api(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DeleteSecurityConfigurationResponse`
- **Returns (raw)**: `ApiResult[DeleteSecurityConfigurationResponse, DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody]`
- **Error**: `DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSecurityConfigurationResponse` | `amazon_emr/models/delete_security_configuration_response.py` |
| `DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody` | `amazon_emr/errors/delete_security_configuration_amazon_emr_security_configuration_api_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.security_configuration_api.describe_security_configuration

- **Route**: `POST /#DescribeSecurityConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_security_configuration(x_amz_target: XAmzTargetDescribeSecurityConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSecurityConfigurationErrorBody]`
- **Error**: `DescribeSecurityConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSecurityConfigurationOrStr` | `amazon_emr/models/enums/x_amz_target_describe_security_configuration.py` |
| `DescribeSecurityConfigurationErrorBody` | `amazon_emr/errors/describe_security_configuration_error.py` |

### client.security_configuration_api.describe_security_configuration_amazon_emr_security_configuration_api

- **Route**: `GET /securityconfigurations/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def describe_security_configuration_amazon_emr_security_configuration_api(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DescribeSecurityConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeSecurityConfigurationResponse, DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody]`
- **Error**: `DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSecurityConfigurationResponse` | `amazon_emr/models/describe_security_configuration_response.py` |
| `DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody` | `amazon_emr/errors/describe_security_configuration_amazon_emr_security_configuration_api_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.security_configuration_api.list_security_configurations

- **Route**: `POST /#ListSecurityConfigurations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_security_configurations(x_amz_target: XAmzTargetListSecurityConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSecurityConfigurationsErrorBody]`
- **Error**: `ListSecurityConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSecurityConfigurationsOrStr` | `amazon_emr/models/enums/x_amz_target_list_security_configurations.py` |
| `ListSecurityConfigurationsErrorBody` | `amazon_emr/errors/list_security_configurations_error.py` |

### client.security_configuration_api.list_security_configurations_amazon_emr_security_configuration_api

- **Route**: `GET /securityconfigurations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def list_security_configurations_amazon_emr_security_configuration_api(*, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `created_after` — query `createdAfter` · `created_before` — query `createdBefore` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSecurityConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListSecurityConfigurationsResponse, ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody]`
- **Error**: `ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityConfigurationsResponse` | `amazon_emr/models/list_security_configurations_response.py` |
| `ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody` | `amazon_emr/errors/list_security_configurations_amazon_emr_security_configuration_api_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

