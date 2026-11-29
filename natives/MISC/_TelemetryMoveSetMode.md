---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _TELEMETRY_MOVE_SET_MODE

```c
// 0xB5B47C81DEFFDD2D
void _TELEMETRY_MOVE_SET_MODE(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CAE30",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(modeHash, submodeHash) -> 141baf210(mode, sub, 0): compares mode with \"OnFoot\" 0xF5A638B9 and \"InVehicle\" 0x579FFAC8, accumulates player distance (DAT_1476cfab4) and time, emits metric \"MOVE_OVER\" when the mode changes, else only stores the submode (DAT_1476cfb1c); scripts pass (fasttravel or InVehicle, taxi/train/bus); MOVE is the metric's own word"
}
```
