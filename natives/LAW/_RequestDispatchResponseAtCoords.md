---
ns: LAW
confidence: rage.tools estimate low
---
## _REQUEST_DISPATCH_RESPONSE_AT_COORDS

```c
// 0x2E89A454BD6A8373
int _REQUEST_DISPATCH_RESPONSE_AT_COORDS(Any p0, Any p1, float p2, float p3, float p4, BOOL p5, BOOL p6);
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
 "rva": "0x03E828D0",
 "calls": 4,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "LAW::_REQUEST_DISPATCH_RESPONSE_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 7 cells -> int: the handler ignores every argument and returns -1 (a stub); scripts pass 0/1 literals in cubanvaultrobbery; only the bracket and the earlier estimate support the name"
}
```
