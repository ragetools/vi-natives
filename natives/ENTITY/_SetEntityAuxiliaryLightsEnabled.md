---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_AUXILIARY_LIGHTS_ENABLED

```c
// 0xB89B3E498232E254
void _SET_ENTITY_AUXILIARY_LIGHTS_ENABLED(Entity p0, BOOL p1);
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
 "estimate": "ENTITY::_SET_ENTITY_AUXILIARY_LIGHTS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): same component as 0x0328 (FUN_145162130); FUN_1454f4350 sets bit 1 of the flags byte of every drawable part (+0x30 list, FUN_1450436f0) and of every light entry (+0x40 list, byte +0x44 stride 0x50); safehousemovefurniture toggles it on three props; meaning of bit 1 unknown"
}
```
