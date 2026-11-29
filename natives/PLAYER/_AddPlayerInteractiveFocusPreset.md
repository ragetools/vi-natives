---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET

```c
// 0x1C4C804DE367770C
void _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET(int p0, Entity p1, unsigned int p2, Any* p3, Any* p4, BOOL p5, Vector3 p6, Entity p7, int p8, float p9, Vector3 p10);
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
 "evidence": "(player, entity, presetHash, shape*, params*, bool, coord, entity, int, float, coord) -> FUN_14451b1d0: entity-anchored (FUN_140350170, FUN_145e54040 with the bool) on the same focus manager as 0x1F40"
}
```
