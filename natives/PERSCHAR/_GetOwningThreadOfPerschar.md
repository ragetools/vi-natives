---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_OWNING_THREAD_OF_PERSCHAR

```c
// 0xC50B713D7C403882
BOOL _GET_OWNING_THREAD_OF_PERSCHAR(Entity p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCB870",
 "calls": 162,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_141310390(pc,&thread,&priority) reads record+0x348 (thread) and pc+0xd8 (priority, -2 invalid) and returns success; scripts compare the thread with GET_ID_OF_THIS_THREAD then take ownership via 0x56F4844DF08DFD65(pc,thread,1,0,255); ordered=false, handler after GET_NUM_* and before GET_PED_ACCURACY"
}
```
