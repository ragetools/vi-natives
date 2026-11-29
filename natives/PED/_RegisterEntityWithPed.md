---
ns: PED
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_WITH_PED

```c
// 0x5EBF4ADCC6B66A5A
void _REGISTER_ENTITY_WITH_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3B60",
 "calls": 652,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_REGISTER_ENTITY_WITH_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity) -> FUN_145b7e780 adds the entity once to a capped list on component FUN_144ef6280 (count +0x194, max +0x190); 0xF2BC1ABE7FE3E12A removes it and sits between _UNBLOCK_PED_EVENT_TYPE and _UNRESERVE_AMBIENT_PEDS, where UNREGISTER_ fits; REGISTER_ fits after _QUERY_PERSCHAR_INDEX_FROM_HASH and before _RELEASE_PERSCHAR_OWNERSHIP but not before REFRESH_CARRIED_PED_FOR_PED ("
}
```
