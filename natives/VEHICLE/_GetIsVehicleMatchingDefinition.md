---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_MATCHING_DEFINITION

```c
// 0x97C581BE878EAE8C
BOOL _GET_IS_VEHICLE_MATCHING_DEFINITION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD22E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_MATCHING_DEFINITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, id) -> bool: CVehicle (0xF820AAA9), FUN_140d35af0 binary-searches the id in table 0x1492e2848 (0x90-byte entries) and evaluates it against the vehicle; ped twin 0xA161 sorts before it"
}
```
