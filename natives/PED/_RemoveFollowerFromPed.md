---
ns: PED
aliases: ["_REMOVE_COMPANION_FROM_PED"]
confidence: rage.tools estimate low
---
## _REMOVE_FOLLOWER_FROM_PED

```c
// 0xF3043095112DFF9F
void _REMOVE_FOLLOWER_FROM_PED(Ped p0, Ped p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD3DE0",
 "calls": 100,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_FOLLOWER_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "needs one ped flagged player (144e238f0); buddy comp (SharedBy29_SetBuddyState) 1439a7210 detaches the other, 142db39b0, group role 0x2000e/0x20010 updates; scripts call (playerPed, ped, 1, 1) unless it is the active switch partner"
}
```
