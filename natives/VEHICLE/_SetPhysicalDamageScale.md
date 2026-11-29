---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_PHYSICAL_DAMAGE_SCALE

```c
// 0x27AF2B2CB362AC7B
void _SET_PHYSICAL_DAMAGE_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90D90",
 "calls": 141,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_PHYSICAL_DAMAGE_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float 0..1) component 0x12: scales each of the +0xC4 entries at +0xC8 by the value; no new evidence for what the entries are"
}
```
