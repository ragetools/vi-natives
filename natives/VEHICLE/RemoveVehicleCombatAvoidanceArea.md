---
ns: VEHICLE
confidence: rage.tools estimate low
---
## REMOVE_VEHICLE_COMBAT_AVOIDANCE_AREA

```c
// 0xBCFFB9AACDAD9EAE
void REMOVE_VEHICLE_COMBAT_AVOIDANCE_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D160",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::REMOVE_VEHICLE_COMBAT_AVOIDANCE_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id): 1424ef5c0 removes the id from the list at DAT_14a4b9c2c/c30 (next to 5A75's table); ids come from a stored record field; GTA V name (one int) fits (REMOVE_VEHICLE_ASSET,0x4AF6 generator child) but the list's meaning is not shown",
 "scripthook_vi_guess": "REMOVE_VEHICLE_COMBAT_AVOIDANCE_AREA",
 "scripthook_vi_confidence": "inferred-medium"
}
```
