---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REMOVE_VEHICLE_ACTIVE_EFFECT

```c
// 0xF5297C699B69D355
void _REMOVE_VEHICLE_ACTIVE_EFFECT(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D0B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_REMOVE_VEHICLE_ACTIVE_EFFECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> when the vehicle has ECS slot 1 (144fe33d0), 1419b4010(id, 4, 0) removes the type-4 entry from the list at component 144db7a10 +0x3c0/+0x3bc; called after SET_TRANSPORT_CONFIG_FLAG 50/51 off; what type 4 is is unread"
}
```
