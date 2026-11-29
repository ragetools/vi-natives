---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _LOAD_SCRIPT_MODULE_ASYNC

```c
// 0x9F27CDC3B3F9CCBF
Any _LOAD_SCRIPT_MODULE_ASYNC(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04503E00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_LOAD_SCRIPT_MODULE_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (i64 token, int id) -> Task: FUN_144515250 looks the id up in the thread context's sorted table (+0x1478 vfunc +0x20, count +0x144, entries +0x148) via FUN_141acdb30 / FUN_143ceb150 and returns an awaitable the script polls with Task.get_IsCompleted; one call, id 30570 with a zero token; what is loaded is a guess; L.. between _LATCH_OBJECT_JOINT and _MODIFY_INFINITE_TRAIL_VISION"
}
```
