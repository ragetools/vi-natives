---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING_NO_DRIVER

```c
// 0x1DDE51CFFBE2E856
void _TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING_NO_DRIVER(Entity p0, int p1, int p2, int p3, int p4, int p5, float p6, BOOL p7, float p8, BOOL p9, int p10, float p11, float p12, Entity p13, Any* p14, float p15, float p16, BOOL p17, float p18, float p19, int p20);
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
* **p16**:
* **p17**:
* **p18**:
* **p19**:
* **p20**:

## Research
```json
{
 "rva": "0x04A95C70",
 "calls": 102,
 "arg_cells": 23,
 "return_cells": 0,
 "evidence": "(vehicle, 21 flat params) -> FUN_144a9a090 builds the same waypoint struct and calls FUN_1459b17d0 with a null ped and the vehicle; the vehicle-only sibling of 0x24E30812CEDC0559, between the ADVANCED and flat forms in handler order"
}
```
