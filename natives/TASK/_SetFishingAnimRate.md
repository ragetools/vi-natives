---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_FISHING_ANIM_RATE

```c
// 0x8CFC4B146284F076
BOOL _SET_FISHING_ANIM_RATE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8F4E0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_SET_FISHING_ANIM_RATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float) -> bool: ped task 0x1bb from the task tree (14433a9f0) +0x810 = value; fishing script passes 1.0 and 0.2 in states 5/6 right before _SET_FISHING_ROD_FLAGS(ped, 256, 0); after _SET_FISHING_BAIT; quantity guessed"
}
```
