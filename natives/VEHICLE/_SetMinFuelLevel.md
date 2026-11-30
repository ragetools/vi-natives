---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_MIN_FUEL_LEVEL

```c
// 0x6B5AE56CDDA2D72A
void _SET_MIN_FUEL_LEVEL(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A905B0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_MIN_FUEL_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, float) -> fuel component 0x12 entries (+0xc4 count, 0x14-byte capacity/level/fraction): stores clamp(f,0,1) and raises level to at least fraction*capacity; scripts pass 0/0.05 beside 0x27AF"
}
```
