---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPTED_DYNAMIC_BEHAVIOUR_OF_PED

```c
// 0x5026F2526045E63E
int _GET_SCRIPTED_DYNAMIC_BEHAVIOUR_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE800",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> hash at *(+0x48) of component FUN_1456e0320; scripts compare it with \"compounds/dynamic/bank_guard_on_break*\" right after GET_SCRIPT_TASK_STATUS(ped,196) (196 = USE_SCRIPTED_DYNAMIC_BEHAVIOUR in the alphabetical task enum) and before _TASK_USE_SCRIPTED_DYNAMIC_BEHAVIOUR"
}
```
