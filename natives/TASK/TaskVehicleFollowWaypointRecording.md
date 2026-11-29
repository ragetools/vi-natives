---
ns: TASK
confidence: rage.tools exe-behaviour+list-signature-differs
---
## TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING

```c
// 0x24E30812CEDC0559
void TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING(Entity p0, Entity p1, int p2, unsigned int p3, int p4, int p5, int p6, float p7, BOOL p8, float p9, BOOL p10, int p11, float p12, int p13, Entity p14, Any p15, int p16, float p17, BOOL p18, float p19, float p20);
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
 "rva": "0x04A95DE0",
 "calls": 570,
 "arg_cells": 24,
 "return_cells": 0,
 "evidence": "raised: the two shipped siblings _TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING_ADVANCED (0x34E6, struct form, FUN_144a9a1e0) and _NO_DRIVER (0x1DDE, no ped, FUN_144a9a090) sit just before it and all three end in FUN_1459b17d0 (waypoint-recording vehicle task); this one takes (ped, vehicle, recording...) with the ped allowed null, the full form; under '_' < end the unsuffixed name sorts right after both "
}
```
