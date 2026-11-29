---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DRIVER_AI_RESET

```c
// 0x0261F9CB4CC307DC
void _SET_VEHICLE_DRIVER_AI_RESET(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD050",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DRIVER_AI_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle); 1444f7b10: vehicle (140d35050), driver AI component 0x30011 (144e24670), 14114d590(ai, 1) resets +0x130 from +0x700 and sets +0x3023; always right after _CLEAR_VEHICLE_TASKS, before _IS_VEHICLE_BROUGHT_TO_HALT; sorts after 0xB07552FE99D2DBBD"
}
```
