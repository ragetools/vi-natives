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
 "estimate_evidence": "twin of 0x4601: same targetting component 0x3b (gets or adds), stores a 16-byte vector at +0x70 instead of +0x60; one script sets a stored Vector3 on a perschar ped while the player is in two script areas"
}
```
