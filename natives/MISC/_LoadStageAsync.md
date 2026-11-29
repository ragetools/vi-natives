---
ns: MISC
confidence: rage.tools estimate low
---
## _LOAD_STAGE_ASYNC

```c
// 0x0DD97259FFBCB442
Any _LOAD_STAGE_ASYNC(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0F580",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_LOAD_STAGE_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (stage 1..4, 64-bit token, flags 0x8000002E) -> System.Threading.Tasks.Task: 143c2af30 returns a completed Task when 142d0f6c0(stage) (state +0x38 == 2 of singleton 142d0f590) else registers a waiter for the current thread (thread record +0x348) via 142d0f6e0; dronerace awaits stages 2, 3, 4 in turn; what the stages are is unread"
}
```
