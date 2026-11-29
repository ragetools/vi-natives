---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_OWNED_BY_PED

```c
// 0xADD7D9C0205EDC80
void _SET_OBJECT_OWNED_BY_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C173D0",
 "calls": 24,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_OWNED_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object (14133bbd0) + ped (CPed 0x94821659) -> 1418175e0 links the two entity ids; callers pass PLAYER_PED_ID or a scenario ped (yardsale, TASK_START_SCENARIO_IN_PLACE_HASH); between _SET_OBJECT_KICKABLE and SET_OBJECT_PHYSICS_PARAMS"
}
```
