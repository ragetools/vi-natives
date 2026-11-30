---
ns: PED
aliases: ["CLONE_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLONE_PED_ASYNC

```c
// 0x8028290CFD9E5C58
Any _CLONE_PED_ASYNC(Ped p0, BOOL p1, BOOL p2, Any p3, BOOL p4, Any cancelToken, int typeHandle);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **cancelToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04BC8A50",
 "calls": 6,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "(ped, b, b, -, b, token, type) -> Task<Handle>: clone core FUN_145c4f370(ped, 1, ...) with async completion; drone/heist scripts await it for the cloned ped | blind second reading: _CLONE_PED_ASYNC"
}
```
