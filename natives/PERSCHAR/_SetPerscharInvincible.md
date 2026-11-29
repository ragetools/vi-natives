---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_INVINCIBLE

```c
// 0x74F8B4CEE63F4C87
void _SET_PERSCHAR_INVINCIBLE(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDACD0",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_INVINCIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, bool): FUN_144bdfc80 looks the hash up in the perschar table FUN_144fcd1c0 (record+0xcb==1), FUN_14285ba10(rec,b), then on the spawned ped writes !b to the incapacitation component 0x15 (FUN_145049640/144bbc750), FUN_1457638a0 and ped flag 0x1cf; call sites pass \"cal\"/\"brian\" with 1/0 next to SET_ENTITY_INVINCIBLE; the word invincible is a guess; sorts SET_PED_WETN"
}
```
