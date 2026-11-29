---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_WEAPON_PICKUP_DATA

```c
// 0x71F899B60AD82152
BOOL _TAG_GET_WEAPON_PICKUP_DATA(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467CA0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope, &out) -> 1429fe4f0 (scope list +0x1c0/+0x1c8) copies an 80-byte record, returns found; between shipped _TAG_GET_VOLUME and _TAG_GET_WEAPON_PICKUP, the _DATA-before-getter pattern"
}
```
