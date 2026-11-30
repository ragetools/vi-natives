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
 "estimate_evidence": "Dynamic entity: component 0x25 (same as EE25); when it is active, calls its vtable finish. Called once when the script makes the vehicle dynamic again. SET_ENTITY_LIGHTS rejected: no toggle argument.",
 "scripthook_vi_guess": "SET_ENTITY_LIGHTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
