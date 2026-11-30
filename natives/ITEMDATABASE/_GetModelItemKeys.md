---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_MODEL_ITEM_KEYS

```c
// 0x4FB74118B6329EAD
void _GET_MODEL_ITEM_KEYS(Any p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A84620",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ITEMDATABASE::_GET_MODEL_ITEM_KEYS",
 "estimate_confidence": "low",
 "estimate_evidence": "Table DAT_14a922f30 keyed by the hash fills a script array of item keys; only wrapper calls in native.cs/shared. Noun guessed."
}
```
