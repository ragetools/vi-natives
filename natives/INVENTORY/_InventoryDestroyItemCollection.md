---
ns: INVENTORY
aliases: ["_INVENTORY_DESTROY_CHILD_QUERY"]
confidence: rage.tools exe-ghidra-medium
---
## _INVENTORY_DESTROY_ITEM_COLLECTION

```c
// 0x9BD7612F1564857B
BOOL _INVENTORY_DESTROY_ITEM_COLLECTION(int collectionIndex);
```

## Parameters
* **collectionIndex**:

## Return value

## Research
```json
{
 "rva": "0x03E89D60",
 "calls": 193,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "index<15: calls the slot object's destructor vfunc +0x18 and clears slot 0x1498f7370[index] (id -1, ptr 0); returns whether the index was valid. Scripts call it on f_8 != -1 when 0x3F09 is 0, then set f_8 = -1",
 "estimate": "INVENTORY::_INVENTORY_DESTROY_CHILD_QUERY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: releases slot 0x1498f7378[index] (vfunc +0x18, id -1); the slot object comes from pool 0x147ed1608 via 0x142ec2460 (filled by 0x63DA, state read by 0x3F09, committed by 0x0F6E at 0x3e896a0, parameters set by 0xDBEA), all unnamed; sits between the listing-guess names _INVENTORY_CREATE_ITEM_COLLECTION_WITH_FILTER and _INVENTORY_EQUIP_ITEM_WITH_GUID, which are not firm anchors"
}
```
