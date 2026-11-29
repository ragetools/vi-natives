---
ns: ITEMDATABASE
confidence: rage.tools exe-behaviour-medium
---
## _ITEMDATABASE_GET_ITEM_TINT_INDEX

```c
// 0x0EDEAC7A7A8ED961
int _ITEMDATABASE_GET_ITEM_TINT_INDEX(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8DD90",
 "calls": 31,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(item, p1 unused) -> int: database ready check 1452d3cd0, then 143339ba0 binary-searches DAT_14abb75a0 +0xc8 (12-byte entries) and returns +4, else -1; results feed OBJECT.SET_OBJECT_TINT_INDEX directly; sorts between GET_ITEM_PRICE_MODIFIERS and GET_PRIORITY_ACCESS_AWARD"
}
```
