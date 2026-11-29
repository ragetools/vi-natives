---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _IS_ITEM_IN_PERSCHAR_OUTFIT

```c
// 0x702229C7017811F7
BOOL _IS_ITEM_IN_PERSCHAR_OUTFIT(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E82810",
 "calls": 84,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_ITEM_IN_PERSCHAR_OUTFIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int handle, int64) -> bool: FUN_143eb9560 rejects handle -1 and a zero low word, FUN_141d8e120(&value, handle, 0, 0); scripts pass _GET_HANDLE_OF_PERSCHAR_OUTFIT(lucia, ...) and an item value built from joaat(base); noun guessed"
}
```
