---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_ITEM_CATEGORY

```c
// 0x84DF289BC5755C43
int _GET_ITEM_CATEGORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83C50",
 "calls": 50,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_ITEM_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "Item database DAT_14ab83eb8 lookup (141a1fce0); when loaded (+0x19) returns def+0x10 -> +0x10, else -1; a script compares the value for a vehicle's 'livery' slot item with 0x64A02C1A."
}
```
