---
ns: PED
confidence: rage.tools estimate low
---
## _UPDATE_ENTITY_KNOWLEDGE_FOR_PED

```c
// 0xCFAD082CABF447A9
void _UPDATE_ENTITY_KNOWLEDGE_FOR_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDCB10",
 "calls": 36,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_UPDATE_ENTITY_KNOWLEDGE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity): FUN_144bdd910 gets ped component FUN_144f20050 and calls FUN_141289ca0(comp, entity, 1, 1, 1, 0), registering the entity (the player ped at every call site) in a per-ped knowledge or target list; bracket _UNRESERVE_AMBIENT_PEDS < x < UPDATE_NAVMESH_BLOCKING_OBJECT"
}
```
