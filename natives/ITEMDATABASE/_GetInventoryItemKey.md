---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_INVENTORY_ITEM_KEY

```c
// 0xD5EB6B16E95E5493
int _GET_INVENTORY_ITEM_KEY(int p0);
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
 "estimate": "ITEMDATABASE::_GET_INVENTORY_ITEM_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> int: same pool DAT_14a922ec8, record+0x18; callers test it with an inventory Method_25 and after 0x7C9005E835A5EA6D(id); must sort after 0xCF9E785D13044A44"
}
```
