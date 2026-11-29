---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_COMBAT_GROUP_DEFINITION

```c
// 0x3E488E76D2A7A0E1
BOOL _GET_COMBAT_GROUP_DEFINITION(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1010",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(group hash, &struct) -> found: FUN_140a0f4b0 finds the group in map 0x149e40c58 (registered by _CREATE_COMBAT_GROUP) and FUN_142e88e50 copies its definition at +0x10 to the script struct; scripts read f_18 == 4 before IS_PED_IN_COMBAT checks; sorts after GET_COMBAT_FLOAT"
}
```
