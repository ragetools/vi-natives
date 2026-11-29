---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _HAS_RELATIONSHIP_GROUP_PED

```c
// 0x04446F6A2A65B4B4
BOOL _HAS_RELATIONSHIP_GROUP_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCEFD0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, group hash) -> relationship-group registry DAT_14a9e9058 (the one _IS_RELATIONSHIP_GROUP_AFFECTING_WANTED_LEVEL reads) record by hash, member lookup FUN_1416f6a70(record+0x10, ped), flag +0x34; scripts: if !this(ped, g) && 0x3A69476C51AFF0C9(g) then 0xE90E5163FC1F8EA4(ped, g, 1) (adds the ped, FUN_1424d1610/1640)"
}
```
