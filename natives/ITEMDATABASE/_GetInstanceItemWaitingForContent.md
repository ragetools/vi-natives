---
ns: ITEMDATABASE
aliases: ["_GET_INSTANCE_ITEM_IS_LOADED"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEM_WAITING_FOR_CONTENT

```c
// 0x898283EB3310D61C
BOOL _GET_INSTANCE_ITEM_WAITING_FOR_CONTENT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83660",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_ITEM_WAITING_FOR_CONTENT",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves an int handle in pool DAT_14a922ec8, takes the record guid and looks it up in content map DAT_14a922c08, true when the entry is present/ready; gamemodes returns 5 when true else -1. Pool shared with 0xAE754FE0 and 0xC4A38EA3."
}
```
