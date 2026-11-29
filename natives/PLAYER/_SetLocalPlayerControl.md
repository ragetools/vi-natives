---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_LOCAL_PLAYER_CONTROL

```c
// 0x6C70E4773327B89A
void _SET_LOCAL_PLAYER_CONTROL(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16E40",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_LOCAL_PLAYER_CONTROL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, bool) empty handler; called as (GET_PLAYER_INDEX(), 0) in the 0xE77C20FCE7C8AA9F() branch whose other branch calls SET_PLAYER_CONTROL(_GET_CURRENT_PLAYER_ID(), 3, 0x22AA3641); sorts between SET_DISABLE_TURRET_MOVEMENT and _SET_MOBILE_PHONE_STATE_FOR_PED"
}
```
