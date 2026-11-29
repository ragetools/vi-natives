---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_ADD_COMBAT_PED

```c
// 0xBCB8D01730405DC9
void _STAT_ADD_COMBAT_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04463430",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_ADD_COMBAT_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): sets bits 2 and 3 of byte +0x13 of ped component 0x15 (145049640); scripts call it on invincible, non-ragdoll staged peds with SET_BLOCKING_OF_NON_TEMPORARY_EVENTS and DISABLE_PED_INJURED_ON_GROUND_BEHAVIOUR; the name is a placeholder that sorts before _STAT_CHARACTER_"
}
```
