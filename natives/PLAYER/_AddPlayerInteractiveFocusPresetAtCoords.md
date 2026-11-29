---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_AT_COORDS

```c
// 0x1F402CF6851761F3
void _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_AT_COORDS(int p0, Vector3 p1, unsigned int p2, Any* p3, Any* p4, Vector3 p5, Entity p6, int p7, float p8);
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

## Research
```json
{
 "rva": "0x044FDA50",
 "calls": 441,
 "arg_cells": 12,
 "return_cells": 0,
 "evidence": "(player, coord, presetHash, shape*, params*, coord, entity, int, float) -> FUN_14451ad00 on the focus manager (player ped +0x10C0 +0x10, FUN_145e53950) that _DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET also uses; shape object class 0x18; follows the RDR ..._INTERACTIVE_FOCUS_PRESET naming"
}
```
