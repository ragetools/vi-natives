---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_CHILD_QUERY_RESULTS

```c
// 0xB16211843394CBCF
BOOL _INVENTORY_GET_CHILD_QUERY_RESULTS(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E89F60",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_CHILD_QUERY_RESULTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, queryId, &out) -> bool: object 140c38260(inventory+0x10, id) with state +0xec in 5..6, fills four ints (+4/+0xc of 14001cef0, +0x2c, vfunc +0x68 +8); scripts first require 0x370F(inv, id) == 5 then loop over the out count; sorts before 0x3F09 (_INVENTORY_GET_CHILD_QUERY_STATE, wave 1)"
}
```
