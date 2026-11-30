---
ns: POPULATION
aliases: ["_REMOVE_ALL_ENTITIES_OF_TYPE_IN_AREA"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REMOVE_ALL_AMBIENT_RESTRICTIONS_OF_TYPE_IN_SPHERE

```c
// 0x58ECF63BF0556EC8
void _REMOVE_ALL_AMBIENT_RESTRICTIONS_OF_TYPE_IN_SPHERE(int type, Vector3 coords, float radius);
```

## Parameters
* **type**:
* **coords**:
* **radius**:

## Research
```json
{
 "rva": "0x04505450",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Walks list 0x1492def88 backwards; for entries with +0x9c == type within radius^2 calls FUN_1406bcb70, shared only with _ADD_AMBIENT_AVOIDANCE_RESTRICTION. Removal inferred, body not shown. Types 3,2 before INSTANTLY_FILL_PED_POPULATION. | third blind reading agrees: _REMOVE_ALL_AMBIENT_OF_TYPE_IN_SPHERE"
}
```
