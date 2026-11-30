---
ns: MISC
aliases: ["_IS_ITEM_IN_PERSCHAR_OUTFIT"]
confidence: rage.tools exe-ghidra-consensus
---
## _INSERT_OUTFIT_COLLECTION_ITEM

```c
// 0x702229C7017811F7
BOOL _INSERT_OUTFIT_COLLECTION_ITEM(int collection, Any item);
```

## Parameters
* **collection**:
* **item**:

## Return value

## Research
```json
{
 "rva": "0x03E82810",
 "calls": 84,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(collection handle, item key) -> bool: rejects handle -1 or zero key, then 0x141d8e120(&key, handle, 0, 0), the outfit collection helper _COPY_OUTFIT_COLLECTION_TO_PERSCHAR_OUTFIT uses; scripts add a built item key to a perschar outfit collection | blind second reading: _INSERT_OUTFIT_COLLECTION_ITEM"
}
```
