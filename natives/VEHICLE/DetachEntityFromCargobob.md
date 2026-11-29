---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## DETACH_ENTITY_FROM_CARGOBOB

```c
// 0x91753F641F5D1848
void DETACH_ENTITY_FROM_CARGOBOB(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80620",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::DETACH_ENTITY_FROM_CARGOBOB",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (vehicle, entity) void: impl 144ab7050 resolves arg1 as CVehicle and arg2 as an entity, and only when the entity's attach parent (component 144dc3fe0 +0x40, via 144e72cf0) is that vehicle calls 143867f10(vehicle id, 0), the hook-gadget detach (attachment 144e4f2e0 +0xd8, gadget +0x1c8 entries get +0xf1=1) that DETACH_VEHICLE_FROM_TOW_TRUCK and DETACH_VEHICLE_FROM_ANY_CARGOBOB also "
}
```
