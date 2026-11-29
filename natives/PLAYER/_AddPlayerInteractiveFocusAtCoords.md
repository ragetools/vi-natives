---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_AT_COORDS

```c
// 0xB2320252A44A6C95
void _ADD_PLAYER_INTERACTIVE_FOCUS_AT_COORDS(int p0, Vector3 p1, int p2, Vector3 p3, Entity p4, int p5, float p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044FE090",
 "calls": 31,
 "arg_cells": 10,
 "return_cells": 0,
 "evidence": "10 cells (player, vec3, int, vec3, entity, int, float) -> FUN_14451a930, the coordinate form of the focus adders (no preset object); called with GET_PLAYER_INDEX and paired with _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET"
}
```
