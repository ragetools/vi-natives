---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_AREAS_PLAYER_IS_IN

```c
// 0x5E217FC139B197E3
void _GET_SCRIPT_AREAS_PLAYER_IS_IN(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04501CA0",
 "calls": 63,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(tag hash, &array): local player ped component FUN_144da6540 list +0x1394/+0x1398 (12-byte entries value, hash); allocates a script array (FUN_140aeb590) of the values whose hash matches; scripts compare the elements to _GET_SCRIPT_AREA_FROM_NAME_HASH results and test them with 0x81EB895A8F9063D0"
}
```
