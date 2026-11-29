---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG

```c
// 0xE046A2B252AF148F
BOOL _REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8F170",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(outfitCollection int16, tag) -> bool: same core 1427a4a80 as 0xE971 with value 0, so any item carrying the tag is removed from the collection"
}
```
