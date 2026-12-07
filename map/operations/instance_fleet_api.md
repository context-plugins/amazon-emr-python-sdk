<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceFleetApi — operations

Accessor: `client.instance_fleet_api` · Source: `amazon_emr/apis/instance_fleet_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_fleet_api.add_instance_fleet

- **Route**: `POST /#AddInstanceFleet`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def add_instance_fleet(x_amz_target: XAmzTargetAmazonEmrInstanceFleetApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddInstanceFleetErrorBody]`
- **Error**: `AddInstanceFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrInstanceFleetApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_instance_fleet_api.py` |
| `AddInstanceFleetErrorBody` | `amazon_emr/errors/add_instance_fleet_error.py` |

### client.instance_fleet_api.list_instance_fleets

- **Route**: `POST /#ListInstanceFleets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_instance_fleets(x_amz_target: XAmzTargetListInstanceFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstanceFleetsErrorBody]`
- **Error**: `ListInstanceFleetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInstanceFleetsOrStr` | `amazon_emr/models/enums/x_amz_target_list_instance_fleets.py` |
| `ListInstanceFleetsErrorBody` | `amazon_emr/errors/list_instance_fleets_error.py` |

### client.instance_fleet_api.modify_instance_fleet

- **Route**: `POST /#ModifyInstanceFleet`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def modify_instance_fleet(x_amz_target: XAmzTargetModifyInstanceFleetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyInstanceFleetErrorBody]`
- **Error**: `ModifyInstanceFleetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyInstanceFleetOrStr` | `amazon_emr/models/enums/x_amz_target_modify_instance_fleet.py` |
| `ModifyInstanceFleetErrorBody` | `amazon_emr/errors/modify_instance_fleet_error.py` |

