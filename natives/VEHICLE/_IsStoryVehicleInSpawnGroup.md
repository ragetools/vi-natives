---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_STORY_VEHICLE_IN_SPAWN_GROUP

```c
// 0xF7EA3C00D74A1F86
BOOL _IS_STORY_VEHICLE_IN_SPAWN_GROUP(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503CF0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_STORY_VEHICLE_IN_SPAWN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e53cc0: vehicle component +0x104 spawn-group index != -1 (the index 0x4C2A dereferences); scripts pair it with the ambient-spawn-group-at-coords query 0xE8A7."
}
```
