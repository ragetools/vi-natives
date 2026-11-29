---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_UPDATE_ASYNC

```c
// 0xDE519674CF96B70D
Any _SYNC_UPDATE_ASYNC(Any p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Return value

## Research
```json
{
 "rva": "0x04465A60",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_UPDATE_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (6-cell struct, value, call-site id 43802) -> awaitable the script polls with Task.get_IsCompleted (the 0x8BA8 shape); placeholder"
}
```
