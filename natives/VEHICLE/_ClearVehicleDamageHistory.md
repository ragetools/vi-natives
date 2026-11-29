---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_VEHICLE_DAMAGE_HISTORY

```c
// 0xCF82A1E0E40A9013
void _CLEAR_VEHICLE_DAMAGE_HISTORY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x02B78AE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_VEHICLE_DAMAGE_HISTORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle: component 0x15 (FUN_145049640, created on demand) -> 14015f550 frees the list at +0xfc/+0x100 of 0x1830-byte records; script calls it beside SET_VEHICLE_STRONG and CLEAR_ENTITY_LAST_DAMAGE_ENTITY x2; what the records hold is not read"
}
```
