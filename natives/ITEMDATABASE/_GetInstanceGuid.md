---
ns: ITEMDATABASE
aliases: ["_GET_INVENTORY_ITEM_GUID"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_GUID

```c
// 0xCF9E785D13044A44
Entity _GET_INSTANCE_GUID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A834A0",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Instance pool 14a922ec8 (index<<8 | generation): returns record+0x8, a 16-byte guid. Scripts feed it to 0xC2FB115B (content flags) and 0xFDE509DA."
}
```
