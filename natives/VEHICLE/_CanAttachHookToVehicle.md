---
ns: VEHICLE
aliases: ["_CAN_BOAT_DEPLOY_ANCHOR"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CAN_ATTACH_HOOK_TO_VEHICLE

```c
// 0x0BE9ACFC940DE496
BOOL _CAN_ATTACH_HOOK_TO_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7F4D0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Vehicle state checks plus a bone-index lookup (bone must exist); scripts test it on helicopter-type vehicles in delivery missions. Hook/attach purpose is a guess. | third blind reading agrees: _CAN_ATTACH_TRAILER_TO_VEHICLE"
}
```
