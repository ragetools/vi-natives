---
ns: ENTITY
aliases: ["_REMOVE_ALL_SHOCKING_EVENTS_FOR_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_ALL_NO_COLLISION_ENTITIES

```c
// 0xFB9CDD3093F62E7C
void _REMOVE_ALL_NO_COLLISION_ENTITIES(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10990",
 "calls": 51,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves entity, gets its physics component (archetype slot +0x52) and empties the 12-byte entry array at +0x150 (count +0x14c); a script calls SET_ENTITY_NO_COLLISION_ENTITY(veh, ped, 0) in one branch and this on the vehicle in the other.",
 "estimate": "EVENT::_REMOVE_ALL_SHOCKING_EVENTS_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> component at archetype slot byte +0x52 (1450bb780) -> 143be3b50 (not decompilable); the bracket REMOVE_ALL_RACE..REMOVE_ALL_SHOCKING_EVENTS_OF_TYPE fits; 51 calls in mission cleanups with SET_ENTITY_NO_COLLISION_ENTITY, TASK_CLEAR_LOOK_AT"
}
```
