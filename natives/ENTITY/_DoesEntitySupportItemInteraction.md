---
ns: ENTITY
aliases: ["_IS_MOBILE_CARRY_ACTIVE"]
confidence: rage.tools estimate low
---
## _DOES_ENTITY_SUPPORT_ITEM_INTERACTION

```c
// 0xDEE7A3A2EA5A5AD9
BOOL _DOES_ENTITY_SUPPORT_ITEM_INTERACTION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0250",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_DOES_ENTITY_SUPPORT_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f4310: dynamic entity, FUN_144f661b0(e,1) (the CAN_START_ITEM_INTERACTION lookup) non-null, i.e. an active carry/item interaction; shared.cs requires it on both target and player before a drop call"
}
```
