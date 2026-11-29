---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_USABLE_BY_SCRIPT

```c
// 0x12AA8DACC19C47DC
BOOL _IS_VEHICLE_USABLE_BY_SCRIPT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0D80",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_USABLE_BY_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3a90(vehicle): CVehicle -> thunk FUN_144ee78d0(vehicle), not followed further; story requires it for both the player's and a perschar's vehicle before comparing positions"
}
```
