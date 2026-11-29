---
ns: PED
confidence: rage.tools exe-behaviour
---
## _GET_PED_BLACKBOARD_SCRIPT_HASH

```c
// 0x6816C417B7191100
int _GET_PED_BLACKBOARD_SCRIPT_HASH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCBE30",
 "calls": 50,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, key) -> hash via FUN_14013fb30, the hash reader _GET_PED_BLACKBOARD_HASH uses, with the scope flag 0x200000000 that GET_PED_BLACKBOARD_SCRIPT_INT also passes; sorts between ..._SCRIPT_FLOAT and ..._SCRIPT_INT"
}
```
