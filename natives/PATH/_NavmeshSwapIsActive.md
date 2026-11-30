---
ns: PATH
aliases: ["_NAVMESH_IS_SWAP_ACTIVE"]
confidence: rage.tools exe-ghidra-medium
---
## _NAVMESH_SWAP_IS_ACTIVE

```c
// 0xEA91A0BBA53F6BB3
BOOL _NAVMESH_SWAP_IS_ACTIVE(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2A70",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "searches the pending swap queue then the applied swap table for the hash and returns its active flag; scripts deactivate when true, activate when false; renamed to sort after NAVMESH_REQUEST_PATH"
}
```
