---
ns: ITEMDATABASE
aliases: ["_GET_MODEL_PART_ITEMS"]
confidence: rage.tools estimate low
---
## _GET_MODIFICATION_ITEM_LIST

```c
// 0x2A34841C4E7BC6BE
Entity _GET_MODIFICATION_ITEM_LIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84790",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "ITEMDATABASE::_GET_MODIFICATION_ITEM_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "int key -> item def table DAT_14a922f50 (binary search on +0x20, enabled +0x19), returns a {pointer,count,4} array view of the record's list (+0x10 -> +0x10); shared.cs iterates it and compares elements to an item key; noun guessed"
}
```
