---
ns: VEHICLE
aliases: ["_GET_TRAIN_MODEL_FROM_TRAIN_CONFIG_BY_CAR_INDEX"]
confidence: rage.tools estimate medium
---
## _GET_CARRIAGE_MODEL_FROM_TRAIN_CONFIG

```c
// 0x60660F2A720A095E
unsigned int _GET_CARRIAGE_MODEL_FROM_TRAIN_CONFIG(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A82370",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_CARRIAGE_MODEL_FROM_TRAIN_CONFIG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_BEST_PED_SHORTARM_GUID < GET_BEST_PED_WEAPON_IN_GROUP < GET_BEST_PED_WEAPON_IN_INVENTORY < GET_BEST_PED_WEAPON < GET_CARRIAGE_MODEL_FROM_TRAIN_CONFIG < GET_BREAKABLE_VEHICLE_LOCK_OBJECT < GET_CARRIED_WEAPONS < GET_CLOSEST_VEHICLE < GET_CONVERTIBLE_ROOF_STATE; (trainConfigHash, int index) -> model: 1407957a0 maps the config hash to a config index (0xFF none"
}
```
