---
ns: LAW
confidence: rage.tools estimate low
---
## _REQUEST_DISPATCH_RESPONSE_AT_COORDS

```c
// 0x2E89A454BD6A8373
int _REQUEST_DISPATCH_RESPONSE_AT_COORDS(Any p0, Any p1, Any p2, Any p3, Any p4, BOOL p5, BOOL p6);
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
 "estimate_evidence": "stub: the handler ignores every argument and returns -1; cubanvaultrobbery passes coords, 600.0, 1.0, 0.5, 1, 1 and stores the result; the name rests only on the bracket and the dispatch neighbours"
}
```
