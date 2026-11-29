---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _ALLOW_PERSCHAR_AMBIENT_CONTROL

```c
// 0xC6A930DA49A1808C
void _ALLOW_PERSCHAR_AMBIENT_CONTROL(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC6700",
 "calls": 102,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ALLOW_PERSCHAR_AMBIENT_CONTROL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar handle) -> FUN_140445600; if no other script owns it (FUN_141310390 / FUN_144f61e80) clears bit 0 of +0x1A4 over the node tree (FUN_14198c4d0); sorts after ADD_RELATIONSHIP_GROUP and before APPLY_PED_DAMAGE_PACK; name a guess"
}
```
