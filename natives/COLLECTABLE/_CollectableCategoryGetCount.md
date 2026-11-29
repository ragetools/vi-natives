---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_CATEGORY_GET_NUM_COLLECTABLES"]
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_COUNT

```c
// 0x9D152BCB9D354824
int _COLLECTABLE_CATEGORY_GET_COUNT(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCE730",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(category, subcategory) -> int: 143cea4a0 finds the object 1412d1fc0(DAT_149dc62b8, cat, sub) and returns vfunc +0x48(0), the count _COLLECTABLE_CATEGORY_GET_COLLECTABLES makes before filling its array; must sort between GET_COLLECTABLES and the GET_DATA_ rows, so not GET_NUM_COLLECTABLES"
}
```
