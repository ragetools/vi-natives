---
ns: ENTITY
confidence: rage.tools estimate low
---
## _UPDATE_VISUAL_STATE_ON_ENTITY

```c
// 0xC98DB4FF5D1D01DF
void _UPDATE_VISUAL_STATE_ON_ENTITY(Entity p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C18410",
 "calls": 106,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_UPDATE_VISUAL_STATE_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: entity, 64-bit hash, bool -> swiss table DAT_147661240 keyed by entity handle; 0xCC0AED87BEF84057 and the other 64-bit literals do not resolve in names-text64; real bracket UPDATE_PARTICLE_FX_LOOPED_SCALE..USE_PARTICLE_FX_ASSET"
}
```
