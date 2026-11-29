---
ns: OBJECT
confidence: rage.tools estimate low
---
## _CREATE_OBJECT_ASYNC_FROM_DESCRIPTOR

```c
// 0x5E25DF8A99A4AFA9
Any _CREATE_OBJECT_ASYNC_FROM_DESCRIPTOR(Any p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, int p15);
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
* **p14**:
* **p15**:

## Return value

## Research
```json
{
 "rva": "0x04C12B10",
 "calls": 14,
 "arg_cells": 16,
 "return_cells": 1,
 "estimate": "OBJECT::_CREATE_OBJECT_ASYNC_FROM_DESCRIPTOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14-cell struct copied whole + one value + an int that looks like a call-site id (31788, 30892) -> 144c20ee0 returns a System.Threading.Tasks.Task (callers poll Task.get_IsCompleted); neighbours 0xB5D9 / 0x62D7 follow the same async pattern with a model hash and coords; between _CREATE_MOBILE_PHONE_FOR_PED and CREATE_PICKUP_ROTATE"
}
```
