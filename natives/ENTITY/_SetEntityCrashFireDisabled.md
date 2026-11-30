---
ns: ENTITY
aliases: ["_SET_ENTITY_DISABLE_FIRE", "SET_ENTITY_DISABLE_FIRE"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_CRASH_FIRE_DISABLED

```c
// 0x9D8C4DD8A91F8CA2
void _SET_ENTITY_CRASH_FIRE_DISABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13800",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_CRASH_FIRE_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, BOOL): sets bit 1 of byte +0x10 of the entity's record from FUN_1408be6b0; stuntpromoterplane sets it on props and planes. modpapi _SET_ENTITY_DISABLE_FIRE does not sort between SET_ENTITY_COORDS and SET_ENTITY_CUSTOM_PICKUP_RADIUS."
}
```
