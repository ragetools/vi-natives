---
ns: MISC
aliases: ["_FIND_CLOSEST_POSITION_ASYNC"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _FIND_BEST_RESPAWN_POINT_ASYNC

```c
// 0xC362C39E29C959CE
Any _FIND_BEST_RESPAWN_POINT_ASYNC(int p0, float radius, int p2, Vector3 coords, int kind, Any p5, Any typeHandle);
```

## Parameters
* **p0**:
* **radius**:
* **p2**:
* **coords**:
* **kind**:
* **p5**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x03C18EB0",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "Builds a search request (radius 100.0, coords, kind 7) and returns a script Task awaited in story000 whose result holds InitialRespawnData. | third blind reading agrees: _FIND_BEST_SPAWN_POINT_ASYNC"
}
```
