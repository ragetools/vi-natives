---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_IS_ITEM_CURRENCY

```c
// 0x5244C93E0454924A
BOOL _ITEMDATABASE_IS_ITEM_CURRENCY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8DFD0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_IS_ITEM_CURRENCY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> a global flag (0x147453dbe bit 2) and the hash is one of 0x86C4F67D, 0x06210773, 0x38586BE1 (1433397d0), the same check the cost getters make; script passes 0x86C4F67D; sorts between _IS_INTRINSIC_ITEM and _IS_KEY_VALID"
}
```
