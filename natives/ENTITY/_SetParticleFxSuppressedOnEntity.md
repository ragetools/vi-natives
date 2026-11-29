---
ns: ENTITY
aliases: ["SET_WAIT_FOR_COLLISIONS_BEFORE_PROBE"]
confidence: rage.tools estimate low
---
## _SET_PARTICLE_FX_SUPPRESSED_ON_ENTITY

```c
// 0xC556D3E2BE065033
void _SET_PARTICLE_FX_SUPPRESSED_ON_ENTITY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16AD0",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_PARTICLE_FX_SUPPRESSED_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, BOOL): FUN_145b3e030 sets bit 3 of +0x10 of the component from FUN_141d65440 (clearing only when FUN_14501ce00 passes); the bracket is unordered (NON_LOOPED_COLOUR..BULLET_IMPACT_SCALE), so the name is a placeholder",
 "scripthook_vi_guess": "SET_WAIT_FOR_COLLISIONS_BEFORE_PROBE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
