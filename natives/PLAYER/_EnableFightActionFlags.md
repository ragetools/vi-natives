---
ns: PLAYER
aliases: ["_ENABLE_GAMEPLAY_FEATURES"]
confidence: rage.tools estimate low
---
## _ENABLE_FIGHT_ACTION_FLAGS

```c
// 0x20C9AE54C0C7B553
void _ENABLE_FIGHT_ACTION_FLAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC9AB0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_ENABLE_FIGHT_ACTION_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "local player component (shared with _SET_PED_TARGET_ACTION_DISABLE_FLAGS), dirty bits 10/9, ORs mask&0xff into +0x10868 obj +0xc; inverse of 0xEF83; scripts pass 32/182"
}
```
