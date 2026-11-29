---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REMOVE_ALL_ENTITIES_OF_TYPE_IN_AREA

```c
// 0x58ECF63BF0556EC8
void _REMOVE_ALL_ENTITIES_OF_TYPE_IN_AREA(int p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04505450",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_REMOVE_ALL_ENTITIES_OF_TYPE_IN_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (type, Vector3, radius) -> void: FUN_141af1df0 walks a list comparing entity ids (+0x9c) and positions against the radius; scripts pass types 2 and 3 (vehicle and ped in the entity type byte) with 300.0 beside CLEAR_AREA, REMOVE_ALL_SHOCKING_EVENTS and REMOVE_SHOCKING_EVENT_SPAWN_BLOCKING_AREAS; the operation is inferred from those neighbours"
}
```
