---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_DRUNK_LEVEL

```c
// 0xBC408BA01CA9B0AA
int _GET_PED_DRUNK_LEVEL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCC540",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> int at +8 of the object at +0x1340 of component FUN_1451585e0, the object _SET_PED_DRUNKNESS's off branch resets (FUN_140512970); scripts test >=1 / >=2"
}
```
