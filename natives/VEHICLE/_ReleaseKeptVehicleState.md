---
ns: VEHICLE
aliases: ["_RELEASE_ITEM_SETUP"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _RELEASE_KEPT_VEHICLE_STATE

```c
// 0x18E5C2204FFA7A1F
void _RELEASE_KEPT_VEHICLE_STATE(int stateId);
```

## Parameters
* **stateId**:

## Research
```json
{
 "rva": "0x04A8CC00",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Finds the record with +0x10 == id in list 14a4b9c2c/30, the list _STORE_VEHICLE_STATE appends to, checks ownership (SharedBy12), unlinks and frees it. Scripts release the old id before _STORE_VEHICLE_STATE. KEPT is a synonym of stored for the sort. | adjudicated (A)"
}
```
