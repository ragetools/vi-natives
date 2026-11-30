---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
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
 "evidence": "(vehicle, 12-cell struct) -> bool: copies 0x60 bytes into table 14a4b9c58 entry of the vehicle (stride 0x88) found by 14064b4a0, false if not registered; struct of speeds/distances (0.8, 0.7, 20, 60, 100, 10) set on chase/getaway vehicles | third blind reading agrees: _SET_RUBBER_BANDING_PARAMS"
}
```
