---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_AI_VEHICLE_FLAG

```c
// 0xBFF4BED033D87F63
void _CLEAR_AI_VEHICLE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7F860",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_AI_VEHICLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int bit): clears the bit in the bitset at component 144db6340 +0x5f8+8 and in the driver-AI extension (144e24670 via 141155000) +0x3030; a script clears bit 2; before 0xC94F and _CLEAR_AMBIENT_VEHICLE_RANGE_MULTIPLIER; the setter is elsewhere; words guessed"
}
```
