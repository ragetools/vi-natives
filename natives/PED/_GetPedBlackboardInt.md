---
ns: PED
confidence: rage.tools exe-behaviour
---
## _GET_PED_BLACKBOARD_INT

```c
// 0xEA39920003C072AF
int _GET_PED_BLACKBOARD_INT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCBD00",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, key) -> int: blackboard FUN_144e6e9f0, int reader FUN_1402648b0 with scope 0, the reader GET_PED_BLACKBOARD_SCRIPT_INT uses with scope 2; sits between _GET_PED_BLACKBOARD_HASH and GET_PED_BLACKBOARD_SCRIPT_BOOL, completing BOOL/FLOAT/HASH/INT"
}
```
