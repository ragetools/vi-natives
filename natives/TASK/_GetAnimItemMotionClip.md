---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _GET_ANIM_ITEM_MOTION_CLIP

```c
// 0x80376182069907CD
BOOL _GET_ANIM_ITEM_MOTION_CLIP(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04952D20",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_145947240 finds the item by hash, requires the second item type DAT_146da7588, outputs dict hash (+0x14) and clip hash (+0x18), returns true; the one call site passes them to SetMotion(0xCF5665AC, dict, clip) right after 0x3CF3A8C6822394F8 picked the item"
}
```
