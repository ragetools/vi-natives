---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_WETNESS_AMOUNT

```c
// 0x4C68AA237855126A
float _GET_PED_WETNESS_AMOUNT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDBA0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_142145390 returns max(+0x3a0,+0x3ac) of component FUN_144e726b0, the floats _SET_PED_WETNESS_AMOUNT (FUN_144bdfe50) writes; sorts after GET_PED_TIME_OF_DEATH and before the 0x0D0B neighbour that reads +0x3a4"
}
```
