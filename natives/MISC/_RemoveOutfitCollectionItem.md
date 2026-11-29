---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_OUTFIT_COLLECTION_ITEM

```c
// 0x015459341C6A1F83
BOOL _REMOVE_OUTFIT_COLLECTION_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8F0B0",
 "calls": 92,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(outfitCollection int16, itemHash) -> bool: 142777040 under the outfit-collection lock 0x147895ab8, collection 142772490(index), item registered (140065fb0 / 143e479a0), then deletes every occurrence of the hash from list +0x50 (count +0x4c); same handle space as _REQUEST/_RELEASE_OUTFIT_COLLECTION"
}
```
