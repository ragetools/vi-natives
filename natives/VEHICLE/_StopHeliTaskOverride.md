---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _STOP_HELI_TASK_OVERRIDE

```c
// 0x559F02CA6A239557
void _STOP_HELI_TASK_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD0F0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_STOP_HELI_TASK_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle); 1444f7a60: vehicle type byte +0xfa 5..6 (heli), component 144fe39f0 +0x78, task 0x1ff (1408a3b20), stores -1.0f at +0x878; sorts before _TASK_CLEAR_ITEM_INTERACTION"
}
```
