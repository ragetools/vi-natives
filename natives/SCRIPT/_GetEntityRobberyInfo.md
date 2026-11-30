---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_ROBBERY_INFO

```c
// 0x42781B0042461BAD
BOOL _GET_ENTITY_ROBBERY_INFO(Object p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04468F20",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "14446d080: resolves the object's robbery component and, by the script class of arg2 (0x5678D12F RobberySafeInfo, 0x4DA0B18B RobberyTillInfo, 5 others; names-types.tsv), fills it from component kinds 1,2,4,7,8,0xb,0xe; setter twin is 0xD987FDDB1BFED843"
}
```
