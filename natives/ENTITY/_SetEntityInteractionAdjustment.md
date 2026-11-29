---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_ADJUSTMENT

```c
// 0x4D5D5F12195FFEEE
void _SET_ENTITY_INTERACTION_ADJUSTMENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13D90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_ADJUSTMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int): FUN_143c26f30 -> carriable component 0x21 (FUN_1450da490): copies its +0xda8 config, sets one byte to the int and re-applies it (FUN_141a09da0), or queues the add of component 0x21; couchloader passes 2 on a cargo vehicle next to _SET_CARGO_COMPARTMENT_OPEN; words only sort it between DA24 and 7B6D"
}
```
