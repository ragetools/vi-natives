---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _GET_LOOK_AT_STATE

```c
// 0x7B1CA18912F391E0
unsigned int _GET_LOOK_AT_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BEFF0",
 "calls": 88,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1444f5a50(ped): component FUN_144f99170 (the one TASK_CLEAR_LOOK_AT's helper FUN_1444f7770 uses), index +0x18a8 vs +0x18c4, returns one of four state hashes 0x86989176 (none), 0x30D6B2B2, 0x7365FCE7, 0xC105D843; scripts compare with 0x7365FCE7 / 0x86989176; sorts GET_ITEM_INTERACTION_STATE < it < GET_NAVMESH_*"
}
```
