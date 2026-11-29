---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_INTERACTION_TYPE

```c
// 0x19438C0E76A3F5C0
void _CLEAR_ENTITY_INTERACTION_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C062E0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_INTERACTION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot<4) -> 142ff2bb0 -> 1440cbc40: clears the per-slot hash at +0x188 that wave-3 _SET_ENTITY_INTERACTION_TYPE (C04F, 1440ca960) stores; shared cleanup clears f_34/f_78 here, the fields setup passed to C04F; the next unnamed 0x31FE5F2E6D38E5A1 (clears +0x888 set by F96D) then needs a name above TYPE, e.g. _CLEAR_ENTITY_INTERACTION_VARIANT"
}
```
