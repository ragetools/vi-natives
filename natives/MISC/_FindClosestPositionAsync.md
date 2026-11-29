---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_CLOSEST_POSITION_ASYNC

```c
// 0xC362C39E29C959CE
Any _FIND_CLOSEST_POSITION_ASYNC(int p0, float p1, int p2, Vector3 p3, int p4, Any p5, int p6);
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
 "rva": "0x03C18EB0",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "MISC::_FIND_CLOSEST_POSITION_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, float 100.0, int, vector, int 7, i64, int 46528) -> 145bd02c0 returns a script Task polled with Task.get_IsCompleted (story000); the search kind is unknown; must sort between DF64 and _FIND_ELEVATOR_AT_COORDS"
}
```
