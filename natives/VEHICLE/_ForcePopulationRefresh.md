---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FORCE_POPULATION_REFRESH

```c
// 0x8E7C399BC0AADA18
void _FORCE_POPULATION_REFRESH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A817F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_FORCE_POPULATION_REFRESH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int flags) void: 141db7310 with {flags & 3, no coords}; minigolf and a motel script call it with 0 right before INSTANTLY_FILL_PED_POPULATION and INSTANTLY_FILL_VEHICLE_POPULATION; the order of the four handlers fits AT_COORDS_TASK < AT_COORDS < TASK < bare"
}
```
