---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_GREETING_POSSIBLE

```c
// 0xAE3B9966F92561B0
BOOL _IS_GREETING_POSSIBLE(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BFEA0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "TASK::_IS_GREETING_POSSIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4770(ped, ped): FUN_1436c4870(ped, other) == 1, the subsystem 0x4FC2/0x1D67 use; story calls (perschar ped, PLAYER_PED_ID) and returns early when false; greet word as for 0x4FC2"
}
```
