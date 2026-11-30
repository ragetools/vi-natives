---
ns: VEHICLE
aliases: ["DOES_SCRIPTED_COVER_POINT_EXIST_AT_COORDS"]
confidence: rage.tools estimate low
---
## _IS_PED_ALLOWED_IN_VEHICLE

```c
// 0xAAE34B2F8AF34C8E
BOOL _IS_PED_ALLOWED_IN_VEHICLE(Ped p0, Vehicle p1, BOOL p2, BOOL p3);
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
 "estimate_evidence": "Resolves ped and vehicle and tests the ped against the vehicle with flag hashes 0x9D9049B2 (first bool) and 0x25C77B1E (second bool); robbergetvehicle reacts when it is false.",
 "scripthook_vi_guess": "DOES_SCRIPTED_COVER_POINT_EXIST_AT_COORDS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
