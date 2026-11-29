---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_COLLECTABLES

```c
// 0x7BF294AA422DDE1A
Any _COLLECTABLE_CATEGORY_GET_COLLECTABLES(int p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCE6D0",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(category, subcategory, filter) -> script array: FUN_14208df20 finds the category object FUN_1412d1fc0(DAT_149dc62b8, p1, p2), counts with vfunc +0x48(filter) (the same call 0x9D15 _COLLECTABLE_CATEGORY_GET_NUM_COLLECTABLES makes with 0), allocates a hash array (type 0xFB9ED3D410EDB0D9) and fills it with vfunc +0x70(i) items, keeping those whose +0x38 equals the filter when non-zero; scripts loop "
}
```
