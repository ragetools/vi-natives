---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_INTERACTION_COMPLETION_CALLBACK

```c
// 0x3E19E6E89A725429
void _REGISTER_INTERACTION_COMPLETION_CALLBACK(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504C50",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_REGISTER_INTERACTION_COMPLETION_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle, delegate): FUN_144514750 resolves class 0xD5CBB7E8 and FUN_1436cf4a0 appends the 12-byte callback to list +0x8B0/+0x8B4/+0x8B8 (cap 16), the layout of _REGISTER_INTERACTION_ON_TRIGGERED's list +0x860; a callback seen takes (.., bool) and drains stamina when it is set; which event fires it is a guess; sorts before _REGISTER_INTERACTION_GROUP_FROM_STRUCT so not a"
}
```
