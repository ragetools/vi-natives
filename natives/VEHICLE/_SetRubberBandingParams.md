---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_RUBBER_BANDING_PARAMS

```c
// 0xFC851E041F21E0DA
BOOL _SET_RUBBER_BANDING_PARAMS(Entity p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12);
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

## Return value

## Research
```json
{
 "rva": "0x04A910E0",
 "calls": 19,
 "arg_cells": 14,
 "return_cells": 1,
 "estimate": "VEHICLE::_SET_RUBBER_BANDING_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, 12-cell struct) -> bool: 142e506e0 copies 0x60 bytes into table 14a4b9c58 at the vehicle's pool index (stride 0x88, count 14a4b9c6c); struct {bool, 10, 25, 0.25, 0.5, bool, 50, 30, 100, 15} set by chase/follow missions (freewaychallenge, gangcarfollow) after a driving-style call; purpose guessed"
}
```
