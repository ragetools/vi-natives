---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_HAS_ITEM

```c
// 0xCE80C3D0540CAD29
BOOL _COLLECTABLE_CATEGORY_HAS_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCEC80",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(category, item) -> bool: 143cea170 finds the category (141228130) and tests vfunc +0x50(item) != 0; scripts loop categories asking whether the item belongs and use it beside _COLLECTABLE_GET_CATEGORY; after GET_NUM_TURNED_IN, so HAS_ not CONTAINS"
}
```
