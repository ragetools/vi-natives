---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_EVENT_GROUP_STATE

```c
// 0xAD448C4FA59E71C8
void _SET_EVENT_GROUP_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14FE0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_EVENT_GROUP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, hash): thunk_FUN_142afc500 -> group record thunk_FUN_142ace180 (map beside the compound tables, compound list at +0x18 per wave 3) int +0xc; callers reset with C393 then set it; another script switches on this field of group 0x3A6B47CB \"finalchapter\" (getter 29D2): a state hash; noun EVENT_GROUP only placed to sort before _SET_EVENT_TRACKER_FOR_PED"
}
```
