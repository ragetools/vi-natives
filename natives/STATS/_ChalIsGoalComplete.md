---
ns: STATS
aliases: ["CHAL_MISSION_IS_GOAL_COMPLETE"]
confidence: rage.tools exe-behaviour-medium
---
## _CHAL_IS_GOAL_COMPLETE

```c
// 0x964F8E147088502A
BOOL _CHAL_IS_GOAL_COMPLETE(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCDF90",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "141494f30(challenge, goal): goal record 141494f60 +0x10 bit 0 (CHAL_IS_GOAL_ACTIVE's 143cea9a0 reads bit 5 of the same byte); scripts: if (!this(0x348D4BE2, g) && CHAL_IS_GOAL_ACTIVE(0x348D4BE2, g)) track progress; sorts after CHAL_IS_GOAL_ACTIVE; RDR CHAL_MISSION_IS_GOAL_COMPLETE is the mission variant",
 "scripthook_vi_guess": "CHAL_MISSION_IS_GOAL_COMPLETE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
