---
ns: ITEMDATABASE
aliases: ["_GET_INVENTORY_ITEM_KEY"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEM_DATABASE_KEY

```c
// 0xD5EB6B16E95E5493
int _GET_INSTANCE_ITEM_DATABASE_KEY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A834F0",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_ITEM_DATABASE_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Same instance pool 14a922ec8: returns record+0x18. gamemodes passes the result to an inventory method (Method_25) before reading the instance guid."
}
```
