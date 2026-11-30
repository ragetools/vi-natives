---
ns: VEHICLE
aliases: ["_REMOVE_ENTITY_SPEED_OVERRIDE"]
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_ENTITY_CLEARANCE_RADIUS

```c
// 0x5A75DDC1186C4668
void _REMOVE_ENTITY_CLEARANCE_RADIUS(Entity p0, float radius);
```

## Parameters
* **p0**:
* **radius**:

## Research
```json
{
 "rva": "0x04A8CE90",
 "calls": 44,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, float >= 0) -> 144a5f4f0 deletes the entity id from global hash table 14a4b9bf8, the table _ADD_ENTITY_CLEARANCE_RADIUS inserts id -> float into; scripts call it on the vehicle a ped uses at cleanup",
 "estimate": "ENTITY::_REMOVE_ENTITY_SPEED_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity,float): CEntity resolver; when speed >= 0 calls 144a5f4f0(id,0), which deletes the entity's entry from table 0 at DAT_14a4b9bf8; the float is otherwise unused in this build; literals 5..24 look like speeds"
}
```
