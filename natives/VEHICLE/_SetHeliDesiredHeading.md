---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _SET_HELI_DESIRED_HEADING

```c
// 0xE94D8ED728CDA515
void _SET_HELI_DESIRED_HEADING(Vehicle p0, float heading);
```

## Parameters
* **p0**:
* **heading**:

## Research
```json
{
 "rva": "0x044C3270",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Heli-only (+0xFA == 5): heli task 0x1ff, sets bit 0 of +0x368 and stores the angle wrapped to [0, 2pi) at +0x614; scripts pass -0.5236 rad after 0x54D9 during a waypoint recording",
 "estimate": "VEHICLE::_SET_HELI_DESIRED_HEADING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> FUN_1444ee660: only vehicle type +0xFA == 5 (heli), vehicle task 0x1ff (the task 0x1003 and 0x004E also edit), sets bit 0 of +0x368 and stores the angle wrapped by FUN_145f40820; scripts pass -0.5236 (-30 degrees in radians) after 0x54D9 (waypoint override); which angle is a guess"
}
```
