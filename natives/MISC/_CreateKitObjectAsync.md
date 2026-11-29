---
ns: MISC
confidence: rage.tools estimate low
---
## _CREATE_KIT_OBJECT_ASYNC

```c
// 0x38DF8677F06E106C
Any _CREATE_KIT_OBJECT_ASYNC(int p0, Vector3 p1, Vector3 p2, BOOL p3, Any p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E838F0",
 "calls": 13,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "MISC::_CREATE_KIT_OBJECT_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int item, vec3 pos, vec3 rot, bool, i64, int sourceLine) -> System.Threading.Tasks.Task handle (callers poll Task.get_IsCompleted); same task plumbing (1498f77a8, 140004380, 1413b41f0) as 0x28C0; arg0 from 0x24F3F576(&entity) or tag lookups, near ITEMDATABASE_FILLOUT_ITEM_INFO and DELETE_OBJECT; must sort CREATE_ITEMSET < x < CREATE_LAW_DISPATCH_RESPONSE_FOR_COORDS (0x5B81), hence"
}
```
