---
ns: SCRIPT
aliases: ["_SYNC_UPDATE_ASYNC"]
confidence: rage.tools estimate low
---
## _SYNC_WAIT_FOR_TAG_PED_ASYNC

```c
// 0xDE519674CF96B70D
Any _SYNC_WAIT_FOR_TAG_PED_ASYNC(Any p0, Any p1, Any* p2, Any p3, Any p4, Any p5, Any p6, int p7);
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
 "estimate": "SCRIPT::_SYNC_WAIT_FOR_TAG_PED_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "14447a390 takes a 6-cell spec, a cancellation token and a type handle, returns an awaitable; reaches the _TAG_GET_PED_DATA helper 1429f3be0 and _CREATE_ASYNC_PED_INSIDE_VEHICLE code. Scripts await it with a tag hash."
}
```
