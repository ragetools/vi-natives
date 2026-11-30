---
ns: PED
aliases: ["_IS_PED_USING_VEHICLE"]
confidence: rage.tools estimate low
---
## _IS_PED_USING_VEHICLE_RIDE_POINT

```c
// 0x98D2B14C164B654D
BOOL _IS_PED_USING_VEHICLE_RIDE_POINT(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF6570",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_USING_VEHICLE_RIDE_POINT",
 "estimate_confidence": "low",
 "estimate_evidence": "142146410: walks the ped's attach-parent chain (+0x9c, type 2 = vehicle; with bool, via scenario point) to a vehicle whose model has flag 144fc6490/64b0; scripts use it instead of seat != -1 when the ped has no vehicle"
}
```
