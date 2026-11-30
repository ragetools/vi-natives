---
ns: ENTITY
aliases: ["_SET_TRACK_MODEL_INSTANCES"]
confidence: rage.tools estimate low
---
## _SET_TOWN_PROP_GROUP_ACTIVE

```c
// 0x2182A6CDBAE7E971
void _SET_TOWN_PROP_GROUP_ACTIVE(Any p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16670",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_TOWN_PROP_GROUP_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "143c23500: resolves a 64-bit hash to a model list, and for every entity of those models (map DAT_14a024230) with component 14999b360 adds (BOOL) or removes component 14999b2ec; billionairefun sets it near a hint cam within 500m, clears on cleanup"
}
```
