---
ns: ITEMDATABASE
confidence: rage.tools exe-behaviour-medium
---
## _ITEMDATABASE_GET_BUNDLE_INFO

```c
// 0xCD3C022E858E82B5
BOOL _ITEMDATABASE_GET_BUNDLE_INFO(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D3A0",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(bundle, &info, 0) -> bool: database DAT_14abb9aa8 lookup (1433397f0) filling a 64-byte struct; every caller first checks _ITEMDATABASE_IS_BUNDLE_VALID(key) and then scans an array of the struct for an item; follows _ITEMDATABASE_GET_BUNDLE_ACQUIRE_COSTS_COUNT"
}
```
