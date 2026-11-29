---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_LOCAL_PLAYER_STATE_FLAGS

```c
// 0xE0550C30FFE276C6
void _SET_LOCAL_PLAYER_STATE_FLAGS(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04506C30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_LOCAL_PLAYER_STATE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,mask,bool) -> FUN_144512270: player-info +0x10a0 subobject byte +0x27f8: true sets the mask bits, false clears them; one call (player,1,0) before CLEAR_PED_TASKS"
}
```
