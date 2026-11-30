---
ns: PATH
confidence: rage.tools exe-ghidra-consensus-3
---
## _REMOVE_NAVMESH_BLOCKING_AREA

```c
// 0x289C5B70BC28D030
void _REMOVE_NAVMESH_BLOCKING_AREA(int area);
```

## Parameters
* **area**:

## Research
```json
{
 "rva": "0x04BD40A0",
 "calls": 83,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "script area (resolver shared with _SET_SCRIPT_AREA_*) with flag +0x61 bit 0x10: deletes every extension whose vfunc+0x18(0x6c) is true and refreshes via 140b86c00 (shared with _ADD_NAVMESH_BLOCK*, ADD_AMBIENT_SPAWN_RESTRICTION) | third blind reading agrees: _REMOVE_NAVMESH_BLOCKING_AREA"
}
```
