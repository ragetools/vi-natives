---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_STANCE_STATE

```c
// 0xFBF3B1BC86379A34
void _SET_PLAYER_STANCE_STATE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450BD20",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_STANCE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mode 0..2, bool) -> FUN_14450c3d0 (disassembly): local player ped component 0x20013 (FUN_14040c570, created if missing), then FUN_1439aa7f0(comp, mode != 0, mode == 1 ? 5 : 3, or 0, bool, ...) which edits the +0x2148 -> +0x35bdc state; called (2,1) after TASK_ENTER_COVER, (1,1) after the move-blend setter 0xD1E1, (1,0) after SET_CURRENT_PED_WEAPON, (0,0) at cleanup; no bracket (af"
}
```
