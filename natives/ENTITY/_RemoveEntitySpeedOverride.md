---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_SPEED_OVERRIDE

```c
// 0x5A75DDC1186C4668
void _REMOVE_ENTITY_SPEED_OVERRIDE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8CE90",
 "calls": 44,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_REMOVE_ENTITY_SPEED_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity,float): CEntity resolver; when speed >= 0 calls 144a5f4f0(id,0), which deletes the entity's entry from table 0 at DAT_14a4b9bf8; the float is otherwise unused in this build; literals 5..24 look like speeds"
}
```
