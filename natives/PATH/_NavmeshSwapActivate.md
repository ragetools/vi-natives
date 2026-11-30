---
ns: PATH
aliases: ["_NAVMESH_ACTIVATE_SWAP"]
confidence: rage.tools exe-ghidra-medium
---
## _NAVMESH_SWAP_ACTIVATE

```c
// 0x26DEA6ED83CCB00B
int _NAVMESH_SWAP_ACTIVATE(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD29B0",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "queues (64-bit swap hash, 1) on the navmesh swap list DAT_14a9e88a8, returns 1; scripts call it beside ACTIVATE_INTERIOR_ENTITY_SET; renamed so it sorts after NAVMESH_REQUEST_PATH (NAVMESH_ACTIVATE_SWAP sorts before it)"
}
```
