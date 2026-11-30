---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _FIND_SPAWN_POSITION_FOR_PED

```c
// 0x1A48DC6DBBEB4543
BOOL _FIND_SPAWN_POSITION_FOR_PED(Any* outData, Ped p1, Vector3 coords, float radius, int kind, BOOL p5, BOOL p6, Any callback);
```

## Parameters
* **outData**:
* **p1**:
* **coords**:
* **radius**:
* **kind**:
* **p5**:
* **p6**:
* **callback**:

## Return value

## Research
```json
{
 "rva": "0x03C18F90",
 "calls": 7,
 "arg_cells": 10,
 "return_cells": 1,
 "evidence": "Resolves a ped, runs a position search around coords with radius/kind/flags and optional delegate; story000 passes a perschar ped with 1000.0 and the player at a script area position. | third blind reading agrees: _FIND_SPAWN_POINT_FOR_PED"
}
```
