---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_FILLOUT_ACQUIRE_COST"]
confidence: rage.tools exe-behaviour+list-medium
---
## ITEMDATABASE_FILLOUT_ACQUIRE_COST

```c
// 0x0307BB72CAD44418
BOOL ITEMDATABASE_FILLOUT_ACQUIRE_COST(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8CB50",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143e9ee30 binary-searches the key in the cost table DAT_14abb9aa8 list +0x30 (40-byte entries), the same table and +0x20 count that GET_ACQUIRE_COSTS_COUNT (1420a0680) returns, resizes the script array to that count (141899e20) and fills every 0x30-byte cost entry (141907000) into the nested struct, returns bool; script (key, &struct, 0); RDR2 costtype argument absent (GTA VI 3rd arg unused, trail"
}
```
