---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_INSTANCE_ENABLED

```c
// 0x82C5FC3BCF4C3D2F
void _SET_INSTANCE_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8FE80",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (instance handle, bool) -> 1415a47d0: pool DAT_14a922ec8 (index<<8 | generation) record byte +0x50 = bool, the flag _DO_ANY_INVENTORY_ITEMS_HAVE_FLAG walks; gamemodes calls (h, 0) right after 0xDC18(h, 1); noun INSTANCE follows _GET_INSTANCE_ITEM_IS_LOADED"
}
```
