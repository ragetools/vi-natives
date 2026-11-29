---
ns: ENTITY
aliases: ["USE_FOOTSTEP_SCRIPT_SWEETENERS"]
confidence: rage.tools estimate low
---
## _UPDATE_RENDER_FLAGS_ON_ENTITY

```c
// 0xAE2EBD5AE0226149
void _UPDATE_RENDER_FLAGS_ON_ENTITY(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C18300",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_UPDATE_RENDER_FLAGS_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int, int) -> 14156adc0 under lock 0x147663cc0: entity record bytes +0x6f/+0x70, then 141a01960, the writer of B385/8322; scripts call (e,0,0) on reset next to B385(e,0,-1); between UPDATE_PARTICLE_FX_LOOPED_SCALE and USE_PARTICLE_FX_ASSET",
 "scripthook_vi_guess": "USE_FOOTSTEP_SCRIPT_SWEETENERS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
