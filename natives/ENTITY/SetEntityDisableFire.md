---
ns: ENTITY
aliases: ["_SET_ENTITY_DISABLE_FIRE"]
confidence: rage.tools estimate low
---
## SET_ENTITY_DISABLE_FIRE

```c
// 0x9D8C4DD8A91F8CA2
void SET_ENTITY_DISABLE_FIRE(Entity p0, BOOL p1);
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
 "estimate": "ENTITY::SET_ENTITY_DISABLE_FIRE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: RDR2 name, (entity, BOOL): FUN_143c27a20 on a generic entity (FUN_140350170, 0xB1389614) sets bit 1 of byte +0x10 of FUN_1408be6b0's record; stuntpromoterplane sets it on props/planes before registering them in a scene and clears it later; sorts SET_ENTITY_COORDS..SET_ENTITY_DYNAMIC, but after SET_ENTITY_CUSTOM_PICKUP_RADIUS (layout) only if that anchor is wrong; nothing in the cod"
}
```
