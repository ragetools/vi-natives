---
ns: PATH
confidence: rage.tools estimate medium
---
## _NAVMESH_IS_SWAP_LOADED_AT_COORDS

```c
// 0xD43C85B2C1B32EA3
BOOL _NAVMESH_IS_SWAP_LOADED_AT_COORDS(Any p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD2AD0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PATH::_NAVMESH_IS_SWAP_LOADED_AT_COORDS",
 "estimate_confidence": "medium",
 "estimate_evidence": "bracket: (swap id, Vector3) -> FUN_143a92030: id checked by FUN_1419f1620, coords mapped to a cell (FUN_145104670, FUN_144f0eb80) and the cell list searched for the id; the script passes the id it gives _NAVMESH_IS_SWAP_ACTIVE/_ACTIVATE_SWAP, with ARE_ALL_NAVMESH_REGIONS_LOADED"
}
```
