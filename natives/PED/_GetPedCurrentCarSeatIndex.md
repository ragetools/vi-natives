---
ns: PED
aliases: ["GET_PED_CROUCH_MOVEMENT"]
confidence: rage.tools estimate low
---
## _GET_PED_CURRENT_CAR_SEAT_INDEX

```c
// 0x294D59B6750719B8
int _GET_PED_CURRENT_CAR_SEAT_INDEX(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC1B0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_CURRENT_CAR_SEAT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle?, ped) -> int: FUN_145928500 resolves arg0; if its +0xf40 entity is the ped it takes seat 0x12 (-2 on flags +0xd01), else seat search FUN_145264da0 (<=0x13) mapped through FUN_1453c3690/FUN_14415a740; -1 when absent; 1 call with a global",
 "scripthook_vi_guess": "GET_PED_CROUCH_MOVEMENT",
 "scripthook_vi_confidence": "inferred-medium"
}
```
