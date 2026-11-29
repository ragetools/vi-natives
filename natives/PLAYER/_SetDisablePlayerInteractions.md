---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_DISABLE_PLAYER_INTERACTIONS

```c
// 0x34F56E76DC3AA7C8
void _SET_DISABLE_PLAYER_INTERACTIONS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045063F0",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_DISABLE_PLAYER_INTERACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): FUN_144512910 passes it to FUN_142e91e00 on object DAT_14a9ec5b0+0x18; scripts set 1 next to _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET and 0 in cleanup next to _OVERRIDE_INTERACTION_MODE(0,1); meaning guessed; between SET_DATA_RECORD_ENABLED and _SET_DRIVE_ARTICULATED_JOINT_ANGLE_STRENGTH"
}
```
