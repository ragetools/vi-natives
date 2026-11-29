---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_AMBIENT_ATTENTION_TIMEOUT_FOR_PED

```c
// 0xFB6FD02E5B5417ED
void _SET_AMBIENT_ATTENTION_TIMEOUT_FOR_PED(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506020",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_AMBIENT_ATTENTION_TIMEOUT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float) -> FUN_144512a60: player-info component of the ped (FUN_144da6540(+0x9C)) +0x2e50 subobject, FUN_1456ecb30(sub, float); story script sets 15.0 on PLAYER_PED_ID right after _SET_PED_BLACKBOARD_INT on the player and a companion and registers a 40 s timer"
}
```
