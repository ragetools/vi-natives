---
ns: ENTITY
aliases: ["_SET_ENTITY_APPEARANCE_STATE"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_BODY_STATE_HASH

```c
// 0x03281C279D719709
void _SET_ENTITY_BODY_STATE_HASH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C130B0",
 "calls": 43,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_BODY_STATE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, hash): stores the hash at +0x4C of the entity's drawable/light component (FUN_145162130), clears +0x56, and for objects reapplies it to each part; scripts call it with state hashes then 0xB89B(entity,1)."
}
```
