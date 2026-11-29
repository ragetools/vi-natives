---
ns: ENTITY
aliases: ["SET_ENTITY_LIGHTS"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_LERP_FINISHED

```c
// 0x470123D0D1D2BAAB
void _SET_ENTITY_LERP_FINISHED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C14520",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_LERP_FINISHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity): FUN_143c26400 -> component 0x25 (FUN_144faf160); when FUN_144f82c90 says it is active, FUN_140156410 ends it; the same script calls it when it makes the vehicle dynamic again after EE25; sorts after EE25, before _SET_ENTITY_LIGHTS_ENABLED",
 "scripthook_vi_guess": "SET_ENTITY_LIGHTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
