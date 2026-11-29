---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_GET_SUBCATEGORY"]
confidence: rage.tools exe-behaviour+list
---
## COLLECTABLE_GET_SUBCATEGORY

```c
// 0x99A897B09FAD4B21
unsigned int COLLECTABLE_GET_SUBCATEGORY(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF390",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "RDR2 list name, free: returns definition +0x34 of the collectable record (FUN_14208de60) where _COLLECTABLE_GET_CATEGORY reads definition +0x30 (FUN_14154f320); scripts call it beside _COLLECTABLE_GET_CATEGORY and pass both to the category data getters; sorts after GET_NUM_FOUND and before 0x6D7D (time found)"
}
```
