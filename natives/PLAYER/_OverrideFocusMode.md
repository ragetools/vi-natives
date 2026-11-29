---
ns: PLAYER
confidence: rage.tools estimate low
---
## _OVERRIDE_FOCUS_MODE

```c
// 0x0CF3C62C507E765A
void _OVERRIDE_FOCUS_MODE(BOOL p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045041A0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_OVERRIDE_FOCUS_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, int) -> void: FUN_142813a60(bool ? value : -1) is a counted push/pop of DAT_146d318a0 (count DAT_1478b1a38) calling vfunc +0x120 of the FUN_1451d1df0 object when its +0x68 == 2, the shape of 0x924B (_OVERRIDE_INTERACTION_MODE, +0x68 == 9) one handler later; scripts call (0,0) right after _UNREGISTER_FOCUS_POINT and SET_PLAYER_FORCED_AIM off; the mode is a guess"
}
```
