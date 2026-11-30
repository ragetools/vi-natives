---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_PAUSED

```c
// 0x15233839FD942F2F
void _SET_PLAYER_ACTION_PAUSED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507300",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_PAUSED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e53ae0 writes bit 28 of flags +0x8c on the class-0xD5CBB7E8 action from the bool; scripts set 1 after 0x948B0AEE2B0AB789 and in cleanup paths; meaning of the bit a guess"
}
```
