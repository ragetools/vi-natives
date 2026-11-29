---
ns: PED
confidence: rage.tools estimate low
---
## _GET_CURRENTLY_CARRIED_ENTITY

```c
// 0x4B9A8E71926063E3
Entity _GET_CURRENTLY_CARRIED_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82A20",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PED::_GET_CURRENTLY_CARRIED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> entity: 140a319b0(ped, 1, 0), and 140445690 writes its handle (zero when none); scripts check DOES_ENTITY_EXIST and two prop models on the player's result; sorts GET_CURRENT_VEHICLE_ITEM < GET_CURRENTLY_ < GET_D; held or carried is unread"
}
```
