---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ADD_ATTACHMENT_EXCLUSION_FOR_VEHICLE

```c
// 0xB32331A3C746CB20
void _ADD_ATTACHMENT_EXCLUSION_FOR_VEHICLE(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E490",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_ADD_ATTACHMENT_EXCLUSION_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, vehicle): first vehicle's attachment component (144e4f2e0) tow arm +0xd8 (flag +0x121 bit 2) gets the second vehicle's pool handle appended to its list +0x290 (count +0x28c, capacity +0x288) by 14389ddd0; before ADD_BOUNDS_TO_AGGREGATE_VOLUME; what the list means is guessed"
}
```
