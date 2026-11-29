---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_OBJECT_ITEM_HASH

```c
// 0x5EBD4F93250CD485
int _GET_OBJECT_ITEM_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF1C0",
 "calls": 287,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1420f45b0(entity): FUN_1407ba630 dynamic entity, FUN_140312470 returns its 32-bit item key; results go to _ITEMDATABASE_DOES_ITEM_HAVE_TAG and to variables named weaponHash; OBJECT is forced by the GET_N..GET_PED bracket"
}
```
