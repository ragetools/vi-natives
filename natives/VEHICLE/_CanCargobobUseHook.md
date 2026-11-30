---
ns: VEHICLE
aliases: ["_CAN_DRIVE_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CAN_CARGOBOB_USE_HOOK

```c
// 0xF6534AAD44D4B5D5
BOOL _CAN_CARGOBOB_USE_HOOK(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7F5A0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Checks vehicle model type and model-data field nonzero; scripts test it before GET_ENTITY_ATTACHED_TO_ANY_HOOK and after DETACH_VEHICLE_FROM_ANY_CARGOBOB. Shares code with ATTACH_VEHICLE_TO_TRAILER. | third blind reading agrees: _CAN_CARGOBOB_USE_HOOK"
}
```
