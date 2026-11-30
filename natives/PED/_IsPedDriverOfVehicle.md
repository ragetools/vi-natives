---
ns: PED
aliases: ["_IS_PED_OPERATING_VEHICLE"]
confidence: rage.tools estimate low
---
## _IS_PED_DRIVER_OF_VEHICLE

```c
// 0xEC62D94C3159124C
BOOL _IS_PED_DRIVER_OF_VEHICLE(Ped p0, Vehicle p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5D00",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_DRIVER_OF_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle passes the seats check, has component 0x12 with flag 0x8 and archetype flag 0xE8D5B353, and its seat-0 occupant is the ped; sorts after IS_PED_ON_VEHICLE"
}
```
