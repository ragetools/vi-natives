---
ns: TASK
confidence: rage.tools estimate low
---
## _REQUEST_SCENARIO_TYPE_TASK

```c
// 0xC1D326E309B1F532
Any _REQUEST_SCENARIO_TYPE_TASK(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04461230",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_REQUEST_SCENARIO_TYPE_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, cancellation token, caller line 30570) -> Task: looks the hash up in table 149dd7c48/c58 (22-bit index + generation), requests it through the scenario request manager 140a54d90 (1429e7d90, refcount +0x3c), else returns a completed task (143ceb150); shared.cs awaits it; sorts after REQUEST_SCENARIO_TYPE_FOR_PED (T > F) and before _REQUEST_THREAD_EXIT"
}
```
