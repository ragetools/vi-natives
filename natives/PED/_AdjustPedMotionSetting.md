---
ns: PED
confidence: rage.tools estimate low
---
## _ADJUST_PED_MOTION_SETTING

```c
// 0xD8FF533273B5F9E3
void _ADJUST_PED_MOTION_SETTING(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FC2C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ADJUST_PED_MOTION_SETTING",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped and writes the byte argument to +0x450 of the ped sub-object at +0x1720 (SharedBy4_TaskSkyDive); one call (PLAYER_PED_ID(), 10) before an anim scene; field meaning unknown."
}
```
