---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FORCE_POPULATION_REFRESH_AT_COORDS

```c
// 0x8935AEE02C9B7EE4
void _FORCE_POPULATION_REFRESH_AT_COORDS(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81730",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_FORCE_POPULATION_REFRESH_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, int flags) void: 141db7310 stores a request {flags & 3, has-coords 1, coords} in DAT_14a922e30..e80 and state DAT_14a922e74 (1, or 2 with 142b2c920 when flag bit 0 is set); 0x8E7C is the same without coords; called in race and motel scripts before INSTANTLY_FILL_*_POPULATION"
}
```
