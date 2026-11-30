---
ns: INVENTORY
aliases: ["_INVENTORY_LOOKUP_BUNDLE_ITEM_COUNT"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_IS_ITEM_BUNDLE_ITEM_COUNT

```c
// 0xE041D5177BD5F2F5
int _INVENTORY_IS_ITEM_BUNDLE_ITEM_COUNT(int inventoryId, Hash itemId);
```

## Parameters
* **inventoryId**:
* **itemId**:

## Return value

## Research
```json
{
 "rva": "0x03E8A9F0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "item definition 14544f0a0, if vfunc +0x90 reports tag 0xA9CC1A47 (bundle) returns count +0x16c, else 0; scripts loop 0..count with 0x2234. Window forces INVENTORY_IS_* | blind second reading: _INVENTORY_IS_ITEM_CHILD_COUNT"
}
```
