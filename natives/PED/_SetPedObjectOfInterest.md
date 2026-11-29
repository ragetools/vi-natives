---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_OBJECT_OF_INTEREST

```c
// 0xB666544A553F11C4
void _SET_PED_OBJECT_OF_INTEREST(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA1C0",
 "calls": 17,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_OBJECT_OF_INTEREST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,entity): motion component FUN_144d9f7c0; FUN_145224ba0 stores the entity reference at +0x1f90 (FUN_145118560 clears it when the handle is null); used on the player with a scene entity and cleared with default; bracket (SET_PED_MONEY, SET_PED_PATH_CLIMB_COST_MODIFIER); meaning guessed"
}
```
