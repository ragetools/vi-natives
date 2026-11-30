---
ns: VEHICLE
aliases: ["_GET_IS_VEHICLE_IN_AIR"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_IS_VEHICLE_GROUNDED

```c
// 0x27E7B33B0CC9215F
BOOL _GET_IS_VEHICLE_GROUNDED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83A20",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Vehicle physics query sharing helpers with SET_VEHICLE_FORWARD_SPEED and collision natives; scripts combine it with upright value < -0.4 and heli/plane class checks, so likely a ground-contact test. | third blind reading agrees: _GET_IS_VEHICLE_GROUNDED"
}
```
