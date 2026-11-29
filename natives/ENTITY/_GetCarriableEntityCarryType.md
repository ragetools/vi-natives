---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_CARRIABLE_ENTITY_CARRY_TYPE

```c
// 0xB40DF5812D83D419
int _GET_CARRIABLE_ENTITY_CARRY_TYPE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08DF0",
 "calls": 120,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "bracket FREEZE_ENTITY_POSITION..GET_CARRIABLE_ENTITY_STATE, after GET_CAM_SPLINE_NODE_PHASE; dynamic entity -> int +0x14 of its carriable data (+0x890 or +0x888 of FUN_1450da490, ped fallbacks) via FUN_1401e85d0; the next native 69BB filters attached carriables by this value; scripts compare == 1 / == 3"
}
```
