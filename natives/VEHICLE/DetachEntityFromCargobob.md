---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium-official
---
## DETACH_ENTITY_FROM_CARGOBOB

```c
// 0x91753F641F5D1848
void DETACH_ENTITY_FROM_CARGOBOB(Vehicle cargobob, Entity p1);
```

## Parameters
* **cargobob**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80620",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Resolves a vehicle and an entity; only if the entity's attach parent is that vehicle, releases the vehicle's pick-up rope gadget (142096c20, rope attachments) and flags each hooked entry to detach; scripts call it after _IS_ENTITY_ATTACHED_TO_VEHICLE and with rope length natives.",
 "estimate": "VEHICLE::DETACH_ENTITY_FROM_CARGOBOB",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (vehicle, entity) void: impl 144ab7050 resolves arg1 as CVehicle and arg2 as an entity, and only when the entity's attach parent (component 144dc3fe0 +0x40, via 144e72cf0) is that vehicle calls 143867f10(vehicle id, 0), the hook-gadget detach (attachment 144e4f2e0 +0xd8, gadget +0x1c8 entries get +0xf1=1) that DETACH_VEHICLE_FROM_TOW_TRUCK and DETACH_VEHICLE_FROM_ANY_CARGOBOB also "
}
```
