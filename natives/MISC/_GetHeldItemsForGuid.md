---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_HELD_ITEMS_FOR_GUID

```c
// 0xD2FA4DD15D9B71AD
BOOL _GET_HELD_ITEMS_FOR_GUID(Any p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E85B60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_HELD_ITEMS_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (i64 pair, &array) -> bool: 143e49430(0, id) record, copies its count/entries into a script array (element type 14abc4288)"
}
```
