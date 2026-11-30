---
ns: SCRIPT
aliases: ["_REQUEST_SCENARIO_TYPE_TASK"]
confidence: rage.tools estimate low
---
## _REQUEST_TASK_BY_ID

```c
// 0xC1D326E309B1F532
Any _REQUEST_TASK_BY_ID(int p0, Any p1, int p2);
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
 "estimate": "SCRIPT::_REQUEST_TASK_BY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the hash up in table 149dd7c48, requests it through the scenario request code (1429e7d90) and returns an awaitable Task; shared.cs awaits it with a cancellation token"
}
```
