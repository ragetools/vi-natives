---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_MODEL_ASYNC

```c
// 0x8D3BF9249A7145EE
Any _REQUEST_MODEL_ASYNC(Any p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04461000",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(model, token, flags 35268) -> Task: validates the model (141947800) and adds a request keyed by its 64-bit id (map 149dd7d18); scripts poll Task.get_IsCompleted, then HAS_MODEL_LOADED; MODEL_ASYNC sorts just before REQUEST_MODEL"
}
```
