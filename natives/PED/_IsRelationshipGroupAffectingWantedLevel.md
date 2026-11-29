---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_RELATIONSHIP_GROUP_AFFECTING_WANTED_LEVEL

```c
// 0xC7365979F2453563
BOOL _IS_RELATIONSHIP_GROUP_AFFECTING_WANTED_LEVEL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2230",
 "calls": 81,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "int group hash -> FUN_144be6c50: looks the hash up in the relationship-group registry DAT_14a9e9058 (+0x78/+0x80 buckets, next at +0x6678*4) and returns record+0x199c8 bit 0, the byte SET_RELATIONSHIP_GROUP_AFFECTS_WANTED_LEVEL writes (FUN_144bdf660 -> FUN_141633d20, +0x10+0x199b8); script: if this(group) == 0 then 0x72B764C3DFEE0542(group, 1); the noun depends on that setter's name"
}
```
