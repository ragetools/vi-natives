---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _COUNT_RELATIONSHIP_GROUP_MEMBERS_IN_COMBAT_IN_AREA

```c
// 0x4717A06054BEA8CB
int _COUNT_RELATIONSHIP_GROUP_MEMBERS_IN_COMBAT_IN_AREA(int p0, Vector3 p1, float p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BC8BB0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "same group lookup (FUN_144bedd50 on DAT_14a9e9058) then FUN_1424d1800 counts members within radius having state bit 3 or a running task 0x1ba (FUN_145203960 on the task tree); scripts require both 0x4717 and 0x620D == 0; sorts after 0x620D"
}
```
