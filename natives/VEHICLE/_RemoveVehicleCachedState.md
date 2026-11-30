---
ns: VEHICLE
aliases: ["REMOVE_VEHICLE_COMBAT_AVOIDANCE_AREA"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _REMOVE_VEHICLE_CACHED_STATE

```c
// 0xBCFFB9AACDAD9EAE
void _REMOVE_VEHICLE_CACHED_STATE(int stateId);
```

## Parameters
* **stateId**:

## Research
```json
{
 "rva": "0x04A8D160",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Unlinks and frees the record with +0x10 == id from list 14a4b9c2c/30, the list _STORE_VEHICLE_STATE appends to, with no owner check (twin of 0x18E5). Scripts remove a non-zero stored id, then make a new one. CACHED sorts before 0x4AF6. | adjudicated (A)",
 "scripthook_vi_guess": "REMOVE_VEHICLE_COMBAT_AVOIDANCE_AREA",
 "scripthook_vi_confidence": "inferred-medium"
}
```
