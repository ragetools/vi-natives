---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG_VALUE

```c
// 0xE9714D059B583460
BOOL _REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG_VALUE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8F110",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(outfitCollection int16, tag, value) -> bool: 1427a4a80 (lock 0x147895ab8, collection +0x7b ready) walks items +0x50, binary-searches the tag list of each item (+0x30, 24-byte entries) for tag, and when value != 0 also its value list (+0x10/+0xc), removing matches; sorts before 0xE046 because '_' < end of name"
}
```
