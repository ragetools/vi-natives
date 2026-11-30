---
ns: DATABINDING
aliases: ["_DATABINDING_ADD_ENTITY"]
confidence: rage.tools estimate low
---
## _DATABINDING_FETCH_DATA_ASYNC

```c
// 0x60C8B2411C930723
Any _DATABINDING_FETCH_DATA_ASYNC(Entity p0, int p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044CCCF0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "DATABINDING::_DATABINDING_FETCH_DATA_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash path struct, token, type) -> task: 1444d0fc0 wraps the path (142318f60), registers it with callback 1444d1070 on manager DAT_149e249a0 (142319060) and returns the awaitable handle; script awaits it with a cancellation token. Path like progress/collectables_card/..."
}
```
