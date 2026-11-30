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
 "estimate_evidence": "returns a Task: completed when 142d0f6c0(stage) already holds, else registers an async request (142d0f6e0); scripts await it for stages 1..4 with typeof(Task)"
}
```
