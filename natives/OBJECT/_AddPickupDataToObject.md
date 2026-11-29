---
ns: OBJECT
confidence: rage.tools estimate low
---
## _ADD_PICKUP_DATA_TO_OBJECT

```c
// 0x6A3EE91456A88ADE
void _ADD_PICKUP_DATA_TO_OBJECT(Entity p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14);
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

## Research
```json
{
 "rva": "0x04C124B0",
 "calls": 2,
 "arg_cells": 16,
 "return_cells": 0,
 "estimate": "OBJECT::_ADD_PICKUP_DATA_TO_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, 14-cell struct) -> 144c22d70: when object component 0xb exists (144f40610) -> 145870980(obj, 0, struct); callers fill the struct with f_44=8192 flags, f_20=-1 and f_50=GET_PED_AMMO_TYPE_FROM_WEAPON(...) (ammo pickup data); sorts after 0x2A16 and before _CAN_PED_ENTER_MOBILE_PHONE_STATE"
}
```
