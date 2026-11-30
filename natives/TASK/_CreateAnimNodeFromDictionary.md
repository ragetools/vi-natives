---
ns: TASK
aliases: ["_GET_ANIM_NODE_FROM_DICTIONARY"]
confidence: rage.tools estimate low
---
## _CREATE_ANIM_NODE_FROM_DICTIONARY

```c
// 0x2D63BC57552DFC2E
Any _CREATE_ANIM_NODE_FROM_DICTIONARY(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04952EA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_CREATE_ANIM_NODE_FROM_DICTIONARY",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, hash, bool) -> 145b17990 binary-searches the 141db6650 table by the first hash then its sub-table by the second and wraps the found object via 14172c920"
}
```
