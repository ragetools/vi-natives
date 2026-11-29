---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_LOCKON_POSITION_FOR_ENTITY

```c
// 0x9F697509DF5DBD25
void _SET_LOCKON_POSITION_FOR_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C157C0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_LOCKON_POSITION_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, vector): FUN_143c24ab0 -> FUN_144118760, same component 0x3b as 4601, vector at +0x70; the script sets it on a perschar ped while the player is in two script areas, compares it with 0x8F9A (getter) and clears it with 0x75ED (RESET_ range); sibling of 4601"
}
```
