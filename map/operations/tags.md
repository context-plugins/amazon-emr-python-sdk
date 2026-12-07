<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_emr/apis/tags.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.add_tags2

- **Route**: `POST /#AddTags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def add_tags2(x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTags2ErrorBody]`
- **Error**: `AddTags2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAddTagsOrStr` | `amazon_emr/models/enums/x_amz_target_add_tags.py` |
| `AddTags2ErrorBody` | `amazon_emr/errors/add_tags2_error.py` |

### client.tags.list_tags_for_resource

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_emr/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_emr/errors/list_tags_for_resource_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.tags.remove_tags2

- **Route**: `POST /#RemoveTags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def remove_tags2(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTags2ErrorBody]`
- **Error**: `RemoveTags2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsOrStr` | `amazon_emr/models/enums/x_amz_target_remove_tags.py` |
| `RemoveTags2ErrorBody` | `amazon_emr/errors/remove_tags2_error.py` |

### client.tags.tag_resource

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_emr/models/tags_request.py` |
| `TagsRequestDict` | `amazon_emr/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_emr/errors/tag_resource_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.tags.untag_resource

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_emr/errors/untag_resource_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

