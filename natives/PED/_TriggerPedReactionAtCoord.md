---
ns: PED
confidence: rage.tools estimate low
---
## _TRIGGER_PED_REACTION_AT_COORD

```c
// 0x7021A23EF6E8E590
void _TRIGGER_PED_REACTION_AT_COORD(Entity p0, Vector3 p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDC680",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_TRIGGER_PED_REACTION_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,vector,int type): FUN_144bddd80 computes the heading from the ped's matrix to the coord, randomises it for types <6 except 2..4, and passes {angle, type, random} to FUN_141476620(ped,..); two calls with type 0 on two tagged peds; bracket _TOGGLE_PLAYER_PED_FLINCH < x < 0x9DB8 < _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP; the earlier model word"
}
```
