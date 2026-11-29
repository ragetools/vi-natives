---
ns: POPULATION
confidence: rage.tools estimate low
---
## _IS_STORY_VEHICLE_IN_SPAWN_GROUP

```c
// 0xF7EA3C00D74A1F86
BOOL _IS_STORY_VEHICLE_IN_SPAWN_GROUP(Entity p0);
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
 "estimate": "POPULATION::_IS_STORY_VEHICLE_IN_SPAWN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: FUN_145e53cc0 = vehicle component FUN_144eb34d0 +0x104 != -1, the spawn-group index 0x4C2A dereferences; scripts pair it with _FIND_AMBIENT_SPAWN_GROUP_AT_COORDS(coords) != -1 on vehicles off the road; sorts before _IS_SWITCH_PARTNER_ACTIVE"
}
```
