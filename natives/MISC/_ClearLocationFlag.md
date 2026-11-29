---
ns: MISC
confidence: rage.tools estimate medium
---
## _CLEAR_LOCATION_FLAG

```c
// 0xC663AE0D5D968A80
void _CLEAR_LOCATION_FLAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCE580",
 "calls": 394,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_LOCATION_FLAG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among ASSISTED_MOVEMENT_FLUSH_ROUTE < CLEAR_PED_COMBAT_STYLE_MOD < CLEAR_PED_COMBAT_STYLE < DOOR_SYSTEM_CLEAR_FORCED_OPEN_PLAYER < CLEAR_LOCATION_FLAG < CLOSE_DOOR < COLLECTABLE_CATEGORY_GET_NUM_COLLECTABLES < COLLECTABLE_CATEGORY_GET_NUM_FOUND < COLLECTABLE_CATEGORY_GET_NUM_TURNED_IN; unordered (between ASSISTED_MOVEMENT_FLUSH_ROUTE and COUNT_PEDS_IN_COMBAT_WITH_TA"
}
```
