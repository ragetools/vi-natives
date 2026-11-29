---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_MIN_FUEL_LEVEL

```c
// 0x6B5AE56CDDA2D72A
void _SET_MIN_FUEL_LEVEL(Entity p0, float p1);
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
 "estimate_evidence": "confidence:low: (vehicle, float) -> component 0x12 (1450572a0) entries (+0xc4 count, +200 array, 0x14 bytes: capacity, level, fraction): 143d2e540 stores clamp(f,0,1) at +8 and raises level to fraction*capacity; 0x27AF2B2CB362AC7B sets the level fraction 0..1 on the same entries and sorts in SET_PE..SET_PI (petrol-like); values 0.05/0.1/1.0; \"fuel\" inferred"
}
```
