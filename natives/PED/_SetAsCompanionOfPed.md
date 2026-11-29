---
ns: PED
confidence: rage.tools estimate low
---
## _SET_AS_COMPANION_OF_PED

```c
// 0xC753288C9B024633
void _SET_AS_COMPANION_OF_PED(Entity p0, Entity p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD5B20",
 "calls": 160,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_SET_AS_COMPANION_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, ped, bool, bool): FUN_144be3a00 needs one player ped, creates components 0x26/0x2000e/0x20010/0x2003a/0x20023 on both and joins the other ped to the player's 0x2000e group; F304 undoes it; no list name in SET_ACCURACY_AGAINST_LOCAL_PLAYER_MODIFIER..SET_BLOCKING_OF_NON_TEMPORARY_EVENTS_FOR_AMBIENT_PEDS_THIS_FRAME (the closer _SET_PED_ACTIVATE_WOUND_EFFECT anchor is on the susp"
}
```
