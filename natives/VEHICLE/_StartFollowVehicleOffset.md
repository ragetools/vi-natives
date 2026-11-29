---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _START_FOLLOW_VEHICLE_OFFSET

```c
// 0xBD344EA606A608E5
void _START_FOLLOW_VEHICLE_OFFSET(Entity p0, Entity p1, float p2, float p3, float p4, float p5, float p6, float p7, float p8, float p9, float p10, BOOL p11, BOOL p12, BOOL p13);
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

## Research
```json
{
 "rva": "0x04A956C0",
 "calls": 2,
 "arg_cells": 16,
 "return_cells": 0,
 "estimate": "VEHICLE::_START_FOLLOW_VEHICLE_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, other vehicle, 9 floats, 3 bools) -> 144a9aa20: two distinct CVehicles, 144a11ba0 finds the first vehicle's engine task 0x224/0x225/0x226 (by type +0xfa: default / 7..8 / 9..11) in component 144fe39f0, 1449fead0 builds the parameters and 144a11b70 applies them; airportheistfinale passes (7.65, +-7.5, 60, 3.77, 0, 0.15, 0.511, 1, 2, 1,1,1); 0x528B stops it; START_F < START"
}
```
