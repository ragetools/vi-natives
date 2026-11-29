---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GAME_OBJECT_FOR_PED

```c
// 0x1782B2A3176DB5F1
void _SET_GAME_OBJECT_FOR_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F920",
 "calls": 37,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_GAME_OBJECT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, object) -> get-or-add ped component 0x20043 (14282f270), 142da40a0 stores the object's pool handle at +0x418 and removes the old object's entry keyed 0x351391B1 (\"sports\") from its comp 0x8000a list (1412f1610); same component as 0x96FB48A4A6113751 and 0xE56DFA02B0C7B1A4; sports framework program 0x9EDAAB12 calls it for player and partner; must sort before 0x0E6AB09603F21411"
}
```
