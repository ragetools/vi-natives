---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_HURT_OR_DEAD_PED_COUNT_IN_LIST

```c
// 0x0EECA5B3CCE76195
int _TAG_GET_HURT_OR_DEAD_PED_COUNT_IN_LIST(unsigned int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044668E0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(list, flags, bool) -> int: 1444760f0 on a ped list (type 0x34D90761) counts members failing 144471150 (the alive check), the complement of shipped _TAG_GET_COUNT_OF_PEDS_IN_LIST; scripts use (list, 1024, 0) >= 2/3 as kill progress; word forced between 0x0556 (_TAG_GET_HOLDING_LIST) and 0x6E37"
}
```
