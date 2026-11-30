---
ns: VEHICLE
aliases: ["_SET_PHYSICAL_DAMAGE_SCALE"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PETROL_LEVEL_FRACTION

```c
// 0x27AF2B2CB362AC7B
void _SET_PETROL_LEVEL_FRACTION(Vehicle p0, float fraction);
```

## Parameters
* **p0**:
* **fraction**:

## Research
```json
{
 "rva": "0x04A90D90",
 "calls": 141,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float 0..1): for each 0x14-byte tank entry at +0xC8 (count +0xC4) calls 14004a980 (shared only with _GET_VEHICLE_PETROL_CAPACITY_AND_LEVEL) with fraction*capacity, clamping level to capacity; scripts pass 1.0 after SET_VEHICLE_FIXED, 0.9/0.1 on boats",
 "estimate": "VEHICLE::_SET_PHYSICAL_DAMAGE_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float 0..1) component 0x12: scales each of the +0xC4 entries at +0xC8 by the value; no new evidence for what the entries are"
}
```
