---
ns: ENTITY
confidence: rage.tools exe-ghidra-medium
---
## _GET_OWNED_ENTITY

```c
// 0x1717D2008BA47666
Entity _GET_OWNED_ENTITY(Entity p0, int ownershipType, BOOL p2);
```

## Parameters
* **p0**:
* **ownershipType**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0BDE0",
 "calls": 160,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "Entity ownership component (shared with _SET_ENTITY_OWNER, GET_PED_INDEX_FROM_ENTITY_INDEX, IS_VEHICLE_STOLEN): looks up slot (type & 0x7f, |0x40 when the bool) and returns the linked entity. Scripts call (PLAYER_PED_ID, 2, 1) and test IS_ENTITY_A_VEHICLE.",
 "estimate": "ENTITY::_GET_OWNED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bracket tightens to GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS..GET_PED_INDEX_FROM_ENTITY_INDEX (144D in between); component FUN_144fc0920 +0x24/+0x28 -> FUN_144fc0990(slot & 0x7f, | 0x40); the other users of 144fc0990 carry no names; relation word unsettled"
}
```
