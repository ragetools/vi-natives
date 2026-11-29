---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_DRIVE_ARTICULATED_JOINT_SPEED_STRENGTH

```c
// 0x1BBAD5B14554E7F0
float _GET_DRIVE_ARTICULATED_JOINT_SPEED_STRENGTH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF0F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, joint) -> float: FUN_1445189e0 validates the joint (FUN_14450d4a0, the check 0x2E1C / 0xF7AD use) then FUN_1405d3d00 returns part +0x190, the field 0xF5D69687CA910266 (_SET_DRIVE_ARTICULATED_JOINT_SPEED_STRENGTH estimate) writes; nieauthored feeds it straight back to 0xF5D6 on a bone index; sorts GET_CURRENT_PLAYER_ID < 0xF7AD < x < GET_ENTITIES_FROM_PROP_SET; field meaning from that esti"
}
```
