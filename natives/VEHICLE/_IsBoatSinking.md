---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _IS_BOAT_SINKING

```c
// 0x6CD4873A6CEDFAC5
BOOL _IS_BOAT_SINKING(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88AD0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "boat component 144f80af0 float +0x5b4 > 0.5; scripts run a 15 s timer while a driveable boat is not in this state and explode/flip it when it is | blind second reading: _IS_BOAT_SINKING"
}
```
