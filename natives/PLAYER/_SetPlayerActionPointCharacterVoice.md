---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_POINT_CHARACTER_VOICE

```c
// 0xA8EB713BC9EADFD5
void _SET_PLAYER_ACTION_POINT_CHARACTER_VOICE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045073A0",
 "calls": 277,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_POINT_CHARACTER_VOICE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445117b0: on the interaction group a nonzero hash queues command 0x146625c90; scripts pass the same per-character hash they give 0x095E71ED26659C90 right after group registration"
}
```
