---
ns: PLAYER
aliases: ["_ADD_PLAYER_INTERACTIVE_FOCUS_PRESET"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_ON_ENTITY

```c
// 0x1C4C804DE367770C
void _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_ON_ENTITY(int p0, Entity p1, Hash p2, Any p3, Any* p4, BOOL p5, Vector3 p6, Entity p7, int p8, float p9, Vector3 p10);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:

## Research
```json
{
 "rva": "0x044FDBD0",
 "calls": 225,
 "arg_cells": 15,
 "return_cells": 0,
 "evidence": "FUN_14451b1d0: entity-anchored twin of _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_AT_COORDS (preset hash, shape, params) on the same focus manager; RDR2 pairs PRESET_AT_COORDS with PRESET_ON_ENTITY, and AtCoords < OnEntity keeps the handler order."
}
```
