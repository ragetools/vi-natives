---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour
---
## _COLLECTABLE_GET_DATA_GUID

```c
// 0xB4FC8C80A0C07ECD
BOOL _COLLECTABLE_GET_DATA_GUID(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCEF80",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(collectable, key, &out) -> found: FUN_143ce9ec0 finds the data value by key on the collectable record (FUN_14154f340), vfunc +0x50 writes 16 bytes; scripts pass key 0x9A7B6E6D \"guid\" and compare the result with Guid.Empty; typed-getter run BOOL(+0x18) < FLOAT(+0x30) < GUID < HASH_AT_INDEX < HASH < INT < STRING < VECTOR before _COLLECTABLE_GET_NUM_FOUND"
}
```
