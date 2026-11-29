---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_MODIFIER_ITEM_KEYS

```c
// 0x8C34ACCDBCC0A7F5
BOOL _GET_MODIFIER_ITEM_KEYS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84850",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_MODIFIER_ITEM_KEYS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, &int[]) -> bool: table DAT_14a922f40, 1403744e0 fills a script array; noun guessed"
}
```
