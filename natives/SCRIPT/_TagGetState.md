---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_STATE

```c
// 0x5F456E2725862BDD
Hash _TAG_GET_STATE(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467920",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(tag,type) -> u16: only for type ped (0x34D90761), finds the tag in the current script's ped list (+0x100) and returns its state word; the one caller passes Hash(\"ped\"). Pairs with _TAG_SET_*_PED_STATE."
}
```
