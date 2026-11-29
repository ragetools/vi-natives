---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_BEHAVIOUR_OVERRIDE_FLAGS

```c
// 0x54A7A9BEF9C3D1B2
void _SET_PLAYER_BEHAVIOUR_OVERRIDE_FLAGS(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507C70",
 "calls": 53,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_BEHAVIOUR_OVERRIDE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mask, bool) -> FUN_144510e30: same local player record (FUN_144510e60) byte +4 OR= mask or AND= NOT mask; calls pass masks 1, 2, 4, 8 and clear all four in a row at cleanup; sibling of 0xDE8B (next byte); between 0xDE8B and SET_PLAYER_CAN_LEAVE_PARACHUTE_SMOKE_TRAIL"
}
```
