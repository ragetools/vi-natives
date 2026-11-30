---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _BRING_VEHICLE_TO_HALT_MS

```c
// 0xCC88631CFFBC6758
void _BRING_VEHICLE_TO_HALT_MS(Vehicle p0, float p1, int p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A7F2D0",
 "calls": 18,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(vehicle, distance float, duration int, bool, bool) -> 143d55610 exactly like BRING_VEHICLE_TO_HALT's handler (next handler, 144abc990) except the duration is multiplied by 0.001 (0x146159ec4 = 0x3a83126f); calls pass 1500/3000 and are followed by _IS_VEHICLE_BROUGHT_TO_HALT; underscore sorts below end of name so it precedes BRING_VEHICLE_TO_HALT"
}
```
