---
ns: MISC
confidence: rage.tools estimate low
---
## _UPDATE_DEREGISTER_SCRIPT_AREA

```c
// 0x24043B60EEECCDDF
BOOL _UPDATE_DEREGISTER_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C17DE0",
 "calls": 54,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_UPDATE_DEREGISTER_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id) -> bool: FUN_145852ab0 -> FUN_141b34930 swap-removes the id from the list +0xb0/+0xb8 of manager DAT_1492c7410 and returns whether it was there; ids from VI_GET_SCRIPT_AREA_BY_NAME, called after delegates are registered; the add is probably 0x6033F30EB6812EBD just before; the word is forced by the same U-range, a guess"
}
```
