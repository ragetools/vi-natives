---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_POINT_DIALOGUE_CONTEXT

```c
// 0x095E71ED26659C90
void _SET_PLAYER_ACTION_POINT_DIALOGUE_CONTEXT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045074B0",
 "calls": 529,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_POINT_DIALOGUE_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144511660: on the interaction group a nonzero hash queues a command (vtable 0x146625cf0); scripts pass hashes built from (\"law\", gender) or the same character hash as 0xA8EB713BC9EADFD5; 529 sites"
}
```
