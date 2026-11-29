---
ns: PED
confidence: rage.tools estimate low
---
## _ADJUST_PED_MOTION_SETTING

```c
// 0xD8FF533273B5F9E3
void _ADJUST_PED_MOTION_SETTING(Entity p0, int p1);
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
 "estimate_evidence": "confidence:low: (ped, int): CPed (FUN_14526e340) -> FUN_14451cd50 writes byte +0x450 of the move-blend component's +0x1720 sub-object (FUN_1405295a0 / FUN_144d9f7c0); one call (PLAYER_PED_ID(), 10); words guessed, sorts between ADD_ and ALTER_"
}
```
