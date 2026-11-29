---
ns: VEHICLE
aliases: ["DOES_SCRIPTED_COVER_POINT_EXIST_AT_COORDS"]
confidence: rage.tools estimate low
---
## _IS_PED_ALLOWED_IN_VEHICLE

```c
// 0xAAE34B2F8AF34C8E
BOOL _IS_PED_ALLOWED_IN_VEHICLE(Entity p0, Entity p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BF3660",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_PED_ALLOWED_IN_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, bool, bool) -> bool: FUN_14385a9b0 tests the ped against the vehicle with flag hashes 0x25C77B1E (2nd bool) and 0x9D9049B2 (1st bool) through FUN_140c8dcd0; robbergetvehicle treats false as failure; hashes unresolved",
 "scripthook_vi_guess": "DOES_SCRIPTED_COVER_POINT_EXIST_AT_COORDS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
