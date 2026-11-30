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
 "estimate_evidence": "Two distinct vehicles; finds the first vehicle's engine task 0x224..0x226 (by vehicle type) and pushes a follow config with the second vehicle, 9 floats and 3 bools; airportheistfinale passes side offset +-7.5; 0x528B ends it."
}
```
