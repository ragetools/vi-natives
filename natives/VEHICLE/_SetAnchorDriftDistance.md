---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ANCHOR_DRIFT_DISTANCE

```c
// 0xF226BDE7A9A50C8F
void _SET_ANCHOR_DRIFT_DISTANCE(Vehicle p0, float distance);
```

## Parameters
* **p0**:
* **distance**:

## Research
```json
{
 "rva": "0x04A8E320",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) boat component 144f80af0 +0x7a0 (or 144dd0a10 +0xd0) anchor object +0x148 = value, re-anchoring (14193a2e0) when anchored; helpers shared with SET_BOAT_ANCHOR; scripts pass 0 with SET_BOAT_ANCHOR(v, 1) | third blind reading agrees: _SET_ANCHOR_DRIFT_DISTANCE"
}
```
