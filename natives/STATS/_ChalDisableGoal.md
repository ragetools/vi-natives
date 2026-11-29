---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _CHAL_DISABLE_GOAL

```c
// 0x5CCA85C227C32007
void _CHAL_DISABLE_GOAL(unsigned int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCDED0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(challenge, goal, bool): 143cea9c0 -> 141494f60 finds the goal (challenge in 0x1492e0468, vfunc +0xc0) and sets bit 3 of +0x10, the bit _CHAL_DISABLE_ALL_GOALS sets on every goal; single-goal form, sorts between it and CHAL_IS_GOAL_ACTIVE"
}
```
