---
ns: ENTITY
aliases: ["_SET_ENTITY_AUXILIARY_LIGHTS_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_BODY_STATE_PARTS_ENABLED

```c
// 0xB89B3E498232E254
void _SET_ENTITY_BODY_STATE_PARTS_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13130",
 "calls": 95,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_BODY_STATE_PARTS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, BOOL): same component as 0x0328 (FUN_145162130); sets bit 1 on every drawable part (+0x30 list) and of every light entry (+0x40 list, 0x50 stride flags +0x44); 95 sites enable it on props after 0x0328."
}
```
