---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_INCLUDED_KITS_FOR_MODEL

```c
// 0x417DA746507A12C5
BOOL _GET_INCLUDED_KITS_FOR_MODEL(int p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85BC0",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(hash, model, &out) -> bool: 140dddf80 maps the hash through the ped model's archetype (+0x99 type 6, +0x21c) table DAT_1478a9640, then outfit table 143e479a0 (DAT_14ab56730) and builds a script array of class 0xACDBF465B568F414 (IncludedKit); callers pass GET_ENTITY_MODEL or _GET_PERSCHAR_MODEL_NAME and test each element with _DOES_KIT_EXIST; GET_INC sorts before GET_INDEXED_ITEM_IN_ITEMSET"
}
```
