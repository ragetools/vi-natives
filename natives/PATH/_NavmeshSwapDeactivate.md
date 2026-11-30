---
ns: PATH
aliases: ["_NAVMESH_DEACTIVATE_SWAP"]
confidence: rage.tools exe-ghidra-medium
---
## _NAVMESH_SWAP_DEACTIVATE

```c
// 0xFC4479F9AD84683D
int _NAVMESH_SWAP_DEACTIVATE(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2A10",
 "calls": 44,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "queues (swap hash, 0) on the same navmesh swap list, returns 1; scripts pair it with DEACTIVATE_INTERIOR_ENTITY_SET; renamed so it sorts after NAVMESH_REQUEST_PATH"
}
```
