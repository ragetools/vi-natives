---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_CAN_ATTACH_TO_ENTITY

```c
// 0x2120C1A1A2CE9F84
void _SET_CAN_ATTACH_TO_ENTITY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12760",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_CAN_ATTACH_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (entity, bool) -> component 144dc3fe0 byte +0x70 = bool; cw SET_TRANSPORT_CONFIG_FLAG, SET_VEHICLE_DOORS_LOCKED; meaning unread; must sort in SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT..SET_CAN_AUTO_VAULT_ON_ENTITY after 14 unnamed handlers"
}
```
