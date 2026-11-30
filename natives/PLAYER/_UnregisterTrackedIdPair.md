---
ns: PLAYER
aliases: ["_UNREGISTER_TRACKED_KEY"]
confidence: rage.tools estimate low
---
## _UNREGISTER_TRACKED_ID_PAIR

```c
// 0x3DF5AF260BEF017B
void _UNREGISTER_TRACKED_ID_PAIR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A9A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_TRACKED_ID_PAIR",
 "estimate_confidence": "low",
 "estimate_evidence": "(lo,hi) 64-bit key -> 1429e5d10 swap-removes the matching 24-byte entry from global list 147bc4e38; shared calls it right after removing the same key from its script set (Method_20); sits after _UNREGISTER_STANDALONE_INTERACTION"
}
```
