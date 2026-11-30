---
ns: SCRIPT
aliases: ["_SYNC_WRITE_ASYNC"]
confidence: rage.tools estimate low
---
## _SYNC_WAIT_FOR_TAG_VEHICLE_ASYNC

```c
// 0xBAE974AEF471004C
Any _SYNC_WAIT_FOR_TAG_VEHICLE_ASYNC(Any p0, Any p1, Any* p2, Any p3, Any p4, Any p5, Any p6, int p7);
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
 "rva": "0x04465AD0",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_WAIT_FOR_TAG_VEHICLE_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "1444795e0: same shape as 0xDE51 (6-cell spec {hash, 'main', coords}, token, type handle) -> awaitable; reaches the _TAG_GET_VEHICLE_DATA helper 1429f61e0. Scripts await it."
}
```
