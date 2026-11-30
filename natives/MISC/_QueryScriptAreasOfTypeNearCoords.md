---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _QUERY_SCRIPT_AREAS_OF_TYPE_NEAR_COORDS

```c
// 0x099EECD180E7F9E9
BOOL _QUERY_SCRIPT_AREAS_OF_TYPE_NEAR_COORDS(Vector3 coords, float radius, int type, Any* outAreas);
```

## Parameters
* **coords**:
* **radius**:
* **type**:
* **outAreas**:

## Return value

## Research
```json
{
 "rva": "0x03C1A100",
 "calls": 8,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "142082c90: type < 10, spatial query (kind 0x6d) at coords with radius whose callback keeps areas whose extension 0x91 field equals type, filling a script array; scripts take outAreas[0] near the player. | third blind reading agrees: _QUERY_SCRIPT_AREAS_AT_COORDS"
}
```
