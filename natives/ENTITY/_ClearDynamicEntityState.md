---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_DYNAMIC_ENTITY_STATE

```c
// 0x765B9BD2CFF1E0E3
void _CLEAR_DYNAMIC_ENTITY_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C127F0",
 "calls": 132,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_DYNAMIC_ENTITY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CDynamicEntity 0x291dd2f1): finds the entity's component by +0x9c (1454bc500, no create) and 14015dfe0(comp,1) releases it; always called before 3C83 and 78CF; the run starts at 4c12450 and runs to CREATE_PICKUP, so CLEAR_ fits, but the state noun is invented ('empty' 0xBBD57BED is one of the states 3C83 sets)"
}
```
