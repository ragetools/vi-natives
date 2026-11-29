---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _HAS_PED_ROBBERY_SITE_FLAG

```c
// 0x3666A6F0D1E16AE4
BOOL _HAS_PED_ROBBERY_SITE_FLAG(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044696A0",
 "calls": 42,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "1420f2f90: site by hash in DAT_14ab76980, finds the ped's entry in site +0xf0/+0xf8 (1406e5ea0) and tests bit arg3 of its bitset +0x18; robberbankjob passes the site hash from 9166 and bit 3"
}
```
