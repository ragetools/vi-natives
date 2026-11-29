---
ns: VEHICLE
aliases: ["VI_CREATE_VEHICLE_ASYNC"]
confidence: rage.tools estimate low
---
## _CREATE_VEHICLE_FROM_SETUP_ASYNC

```c
// 0xE964952958DEF7B3
Any _CREATE_VEHICLE_FROM_SETUP_ASYNC(Any p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, BOOL p7, Any p8, BOOL p9, Any p10, Any p11, Any p12, int p13);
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
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:

## Return value

## Research
```json
{
 "rva": "0x04A80260",
 "calls": 6,
 "arg_cells": 14,
 "return_cells": 1,
 "estimate": "VEHICLE::_CREATE_VEHICLE_FROM_SETUP_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (12-cell setup struct with flag bytes +0x38..+0x46, object, int line) -> Task: 144ab82c0, same request map DAT_14a922f10 as 0xD726, returns a Task the callers poll with Task.get_IsCompleted; last int a source line; after 0xD726, before CREATE_VOLUME_AGGREGATE; noun vehicle guessed",
 "scripthook_vi_guess": "VI_CREATE_VEHICLE_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
