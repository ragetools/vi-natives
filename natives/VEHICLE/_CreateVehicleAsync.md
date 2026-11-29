---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CREATE_VEHICLE_ASYNC

```c
// 0xD726B338CE1546BF
Any _CREATE_VEHICLE_ASYNC(Any p0, Any p1, Any p2, Any p3, Any p4, BOOL p5, Any p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Return value

## Research
```json
{
 "rva": "0x04A801F0",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "VEHICLE::_CREATE_VEHICLE_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (48-byte struct, object, int line) -> Task: 144ab94c0 keys a request in DAT_14a922f10 (next to the vehicle item table DAT_14a922f20) and returns an async handle; the last int is a source-line number (32120); shared polls the result; noun vehicle guessed"
}
```
