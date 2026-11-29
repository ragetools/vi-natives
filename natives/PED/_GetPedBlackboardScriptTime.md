---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_BLACKBOARD_SCRIPT_TIME

```c
// 0x4DDFB6DC7BD01457
unsigned int _GET_PED_BLACKBOARD_SCRIPT_TIME(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCBF10",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, key) -> uint: float reader FUN_1401ff510 with script scope (BTS 0x21, as GET_PED_BLACKBOARD_SCRIPT_FLOAT) times 1000: a time stored in seconds returned in ms; sorts after GET_PED_BLACKBOARD_SCRIPT_INT, before GET_PED_BONE_COORDS"
}
```
