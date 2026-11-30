---
ns: VEHICLE
aliases: ["VI_CREATE_VEHICLE_ASYNC"]
confidence: rage.tools exe-ghidra-consensus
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
 "evidence": "144ab82c0 validates a 12-cell setup struct (flag bytes +0x38..+0x48 the scripts fill), registers a request in the same map as 0xD726 (DAT_14a922f10) and returns a task; native.cs and stuckvehicle await it and read the vehicle handle at +0x28. | blind second reading: _CREATE_VEHICLE_ASYNC",
 "scripthook_vi_guess": "VI_CREATE_VEHICLE_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
