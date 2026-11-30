---
ns: PLAYER
aliases: ["_SET_AMBIENT_ATTENTION_TIMEOUT_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_COMBAT_ALERT_DURATION

```c
// 0xFB6FD02E5B5417ED
void _SET_COMBAT_ALERT_DURATION(Ped p0, float p1);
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
 "estimate": "PLAYER::_SET_COMBAT_ALERT_DURATION",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, seconds): player-info of the ped, sets timer +0x313C = seconds*1000 from now (+0x3140) unless a longer one is running, clears +0x3156; story script sets 15.0 on PLAYER_PED_ID after _SET_PED_BLACKBOARD_INT"
}
```
