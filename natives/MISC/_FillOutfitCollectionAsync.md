---
ns: MISC
confidence: rage.tools estimate low
---
## _FILL_OUTFIT_COLLECTION_ASYNC

```c
// 0x28C06A9D385C0DAE
Any _FILL_OUTFIT_COLLECTION_ASYNC(int p0, Any* p1, Any* p2, Any* p3, BOOL p4, Any p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E84140",
 "calls": 16,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "MISC::_FILL_OUTFIT_COLLECTION_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int destCollection, sourceCollections[] e.g. {_GET_HANDLE_OF_PERSCHAR_OUTFIT}, two filter arrays type_DBE8A30D, bool, i64, sourceLine 38325) -> Task handle (polled with Task.get_IsCompleted); dest is a fresh _REQUEST_OUTFIT_COLLECTION; same task plumbing as 0x38DF; FILL sorts before FIRE_SINGLE_BULLET_BETWEEN_COORDS* (the SHOOT_SINGLE_BULLET_* names at 0x3e842a0..0x3e844a0 only so"
}
```
