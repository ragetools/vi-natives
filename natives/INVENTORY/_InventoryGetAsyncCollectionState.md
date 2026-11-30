---
ns: INVENTORY
aliases: ["_INVENTORY_GET_CHILD_QUERY_STATE"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_GET_ASYNC_COLLECTION_STATE

```c
// 0x3F096D50335764C0
int _INVENTORY_GET_ASYNC_COLLECTION_STATE(int collectionIndex);
```

## Parameters
* **collectionIndex**:

## Return value

## Research
```json
{
 "rva": "0x03E89FC0",
 "calls": 240,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "index<15: returns +0xEC of the object in slot 0x1498f7378[index] (0 if empty); 230 script calls gate 0x9BD7 (destroy) / 0x0F6E (apply) on it being 0 | blind second reading: _INVENTORY_GET_CACHED_COLLECTION_STATE"
}
```
