---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_ON_ENTITY

```c
// 0x1D5E427E8092F3F2
void _ADD_PLAYER_INTERACTIVE_FOCUS_ON_ENTITY(int p0, Entity p1, int p2, Vector3 p3, Entity p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044FE130",
 "calls": 17,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "9 cells (player, entity, int, vec3, entity, int) -> FUN_14451a620 resolving the first entity, the entity form of 0xB232 (no preset object); called with GET_PLAYER_INDEX, GET_ENTITY_COORDS and _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET"
}
```
