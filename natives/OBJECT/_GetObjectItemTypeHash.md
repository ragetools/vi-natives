---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus
---
## _GET_OBJECT_ITEM_TYPE_HASH

```c
// 0x24F3F576C9731D15
int _GET_OBJECT_ITEM_TYPE_HASH(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C138E0",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Pointer to an object handle -> ResolveObjectRef -> object component (shared with ENTITY::_GET_OBJECT_ITEM_HASH users) +0x10 int; scripts pass the result with REQUEST_MODEL/itemset spawning; between GET_OBJECT_FRAGMENT_DAMAGE_HEALTH and GET_OBJECT_TINT_INDEX. | blind second reading: _GET_OBJECT_ITEM_TYPE"
}
```
