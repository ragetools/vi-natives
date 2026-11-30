---
ns: INVENTORY
aliases: ["_INVENTORY_ALLOWS_ITEM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_CHECK_HAS_AWARD

```c
// 0x97EF00AE2929FDB1
BOOL _INVENTORY_CHECK_HAS_AWARD(int inventoryId, Hash award);
```

## Parameters
* **inventoryId**:
* **award**:

## Return value

## Research
```json
{
 "rva": "0x03E89700",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "linear search of the hash in the inventory record's list (+0x4f4 count, +0x4f8 array); scripts test 0x3839ADD8 and grant it with Method_9(hash,0,\"awards\") when absent, also 0xB61CA7EC on jason's inventory. Noun from the awards call site | third blind reading agrees: _INVENTORY_CHECK_AWARD_RECEIVED"
}
```
