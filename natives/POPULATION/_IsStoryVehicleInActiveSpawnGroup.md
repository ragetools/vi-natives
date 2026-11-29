---
ns: POPULATION
confidence: rage.tools estimate low
---
## _IS_STORY_VEHICLE_IN_ACTIVE_SPAWN_GROUP

```c
// 0x4C2A12F35187DD87
BOOL _IS_STORY_VEHICLE_IN_ACTIVE_SPAWN_GROUP(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503C90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "POPULATION::_IS_STORY_VEHICLE_IN_ACTIVE_SPAWN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, CVehicle 0xF820AAA9) -> bool: component FUN_144eb34d0 +0x104 indexes DAT_14a951d08 (the ambient spawn groups of wave 3) and FUN_1430f7010 searches that group's entry lists for the vehicle; scripts test it after 0xF7EA and before IS_POINT_ON_ROAD when picking a recovery vehicle; group semantics guessed"
}
```
