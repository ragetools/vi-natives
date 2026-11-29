---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_PHYSICAL_ATTACHED_TO_VEHICLE_SLOT

```c
// 0xFE34BDA9FCF6B6B6
Entity _GET_PHYSICAL_ATTACHED_TO_VEHICLE_SLOT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A85500",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "VEHICLE::_GET_PHYSICAL_ATTACHED_TO_VEHICLE_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, int -> vehicle component 0x2D (144e4f2e0) +0xd8 list (+0x1c4 count, +0x1c8, 0x290-byte entries) holding an entity id at +0x78; index -1 = first present; returns the entity handle, which scripts DETACH_ENTITY / ATTACH_ENTITY_TO_ENTITY"
}
```
