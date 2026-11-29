---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_ANIM_NODE_FROM_DICTIONARY

```c
// 0x2D63BC57552DFC2E
Any _GET_ANIM_NODE_FROM_DICTIONARY(int p0, int p1, BOOL p2);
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
 "estimate": "TASK::_GET_ANIM_NODE_FROM_DICTIONARY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash, bool) -> node: 145b17990 binary-searches the table of 141db6650 (+0x58/+0x60) by the first hash, then its sub-table by the second, and wraps the found object's vfunc +0x10 with 0xa8a7099a (14172c920); B407AF85 calls it when 0x883D8E18 is false"
}
```
