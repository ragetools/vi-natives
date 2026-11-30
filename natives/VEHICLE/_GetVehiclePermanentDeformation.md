---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_PERMANENT_DEFORMATION

```c
// 0x67DBA2EBEC606795
float _GET_VEHICLE_PERMANENT_DEFORMATION(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86F50",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> 141a9cb10: component 0x15 +0x2a4 cached float, recomputed (dirty bit +0x2b1&4) as the weight(+0xa8)-averaged per-part deformation magnitude /0.3 clamped to 1 (142b89a30); scripts compare 0.2..0.85 next to GET_VEHICLE_ENGINE_HEALTH"
}
```
