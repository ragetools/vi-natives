---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_CATEGORY_NAME

```c
// 0xF137BF05682CC249
int _COLLECTABLE_GET_CATEGORY_NAME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCED40",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(category, subcategory) -> hash: 143cea120 finds the record in the DAT_149dc62b8+0x60 table (142f654a0, the table the category data getters use) and returns vfunc +8; the script boxes it as a HashString with (index + 1, count) for a blip label; longer form sorts before _COLLECTABLE_GET_CATEGORY"
}
```
