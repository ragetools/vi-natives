---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_BOUNDS

```c
// 0x0CD6A57D5C8BD79E
BOOL _SYNC_GET_DATA_BOUNDS(int p0, Vector3* p1, Vector3* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044655C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_BOUNDS",
 "estimate_confidence": "low",
 "estimate_evidence": "14447b120: looks up a record by hash (142b399c0), walks its member ids (142b398f0) and min/max-unions their AABBs at +0x1c0 into two Vector3 outs; returns valid box. Script widens min/max by 10. Prefix kept from the earlier placeholder family for order."
}
```
