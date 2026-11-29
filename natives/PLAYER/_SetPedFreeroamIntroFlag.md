---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PED_FREEROAM_INTRO_FLAG

```c
// 0xACD35AD2F75B0765
void _SET_PED_FREEROAM_INTRO_FLAG(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3A00",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PED_FREEROAM_INTRO_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> FUN_1444eda90: singleton FUN_1451cc7d0 byte +0xd0 = bool; one call after placing a ped with SET_ENTITY_ROTATION in hangoutpartnerfreeroamintro; meaning a guess"
}
```
