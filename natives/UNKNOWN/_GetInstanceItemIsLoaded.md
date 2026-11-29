---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEM_IS_LOADED

```c
// 0x898283EB3310D61C
BOOL _GET_INSTANCE_ITEM_IS_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83660",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_INSTANCE_ITEM_IS_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int handle in pool DAT_14a922ec8 -> 14182a270: record guid in content map DAT_14a922c08 with a live entry +0x18 -> bool; gamemodes returns -1 and sets flag 256 while it is false, 5 once true, then calls 0xDC187D6CAD049810(h,1)"
}
```
