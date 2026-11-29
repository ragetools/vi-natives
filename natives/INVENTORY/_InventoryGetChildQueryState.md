---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_CHILD_QUERY_STATE

```c
// 0x3F096D50335764C0
int _INVENTORY_GET_CHILD_QUERY_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E89FC0",
 "calls": 240,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_CHILD_QUERY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> int: returns +0xec of the object in slot DAT_1498f7378[index]; that object is made by 0x63DA4F4BDF9233AA (143eabd20 -> 142ec2410(inventory, arg2, 1<<slot)) and destroyed by 0x9BD7612F1564857B (vfunc +0x18, slot reset), which scripts call only when this returns 0; it is not the item-collection table (DAT_1498f7140, released by _INVENTORY_RELEASE_ITEM_COLLECTION); what +0x"
}
```
