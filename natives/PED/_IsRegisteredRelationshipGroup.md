---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_REGISTERED_RELATIONSHIP_GROUP

```c
// 0x3A69476C51AFF0C9
BOOL _IS_REGISTERED_RELATIONSHIP_GROUP(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD20F0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "group hash -> FUN_144be6ca0: is there a record for the hash in relationship-group registry DAT_14a9e9058; scripts gate 0xE90E5163FC1F8EA4(ped, group, 1) on it; 0xC74F6C5C007FC0BC calls the same core; GTA V DOES_RELATIONSHIP_GROUP_EXIST does not sort here"
}
```
