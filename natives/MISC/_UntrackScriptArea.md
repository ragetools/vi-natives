---
ns: MISC
aliases: ["_UPDATE_DEREGISTER_SCRIPT_AREA"]
confidence: rage.tools estimate low
---
## _UNTRACK_SCRIPT_AREA

```c
// 0x24043B60EEECCDDF
BOOL _UNTRACK_SCRIPT_AREA(int p0);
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
 "estimate": "MISC::_UNTRACK_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "145852ab0: swap-removes the area id from list +0xb0/+0xb8 of script area manager DAT_1492c7410; scripts call it with _TAG_GET_AREA(...) ids before re-registering area delegates"
}
```
