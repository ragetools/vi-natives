---
ns: PED
confidence: rage.tools exe-behaviour
---
## _GET_PED_SWEAT

```c
// 0x3EBFABE9D5A7677E
float _GET_PED_SWEAT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD940",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_142145420 returns float +0x374 of component FUN_144e726b0, what SET_PED_SWEAT stores; sorts after _GET_PED_STAMINA, before GET_PED_TIME_OF_DEATH"
}
```
