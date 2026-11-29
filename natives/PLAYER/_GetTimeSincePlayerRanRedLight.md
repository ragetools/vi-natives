---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_TIME_SINCE_PLAYER_RAN_RED_LIGHT

```c
// 0x1AD78A0216DC5A93
int _GET_TIME_SINCE_PLAYER_RAN_RED_LIGHT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502360",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_TIME_SINCE_PLAYER_RAN_RED_LIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> int: FUN_1445160b0 = game timer - player info +0x10a0 +0x3658; the same script weights it +10 next to HIT_VEHICLE; sorts after HIT_VEHICLE, the event is a guess"
}
```
