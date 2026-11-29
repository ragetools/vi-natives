---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _UPDATE_OUTFIT_COLLECTION_ITEM

```c
// 0xE06C2F161AC98A65
BOOL _UPDATE_OUTFIT_COLLECTION_ITEM(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E93010",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(collection handle, item key) -> bool: FUN_142777970 locks DAT_147895ab8 (outfit collections), resolves the handle (FUN_142772490), finds the 8-byte item whose first dword matches (+0x50, count +0x4c) and replaces its second dword, true if it changed; scripts pass an item built by func_02151F (category 0x5981C47E); after UNPIN_INTERIOR (DEACTIVATE_INTERIOR_ENTITY_SET starts the next run)"
}
```
