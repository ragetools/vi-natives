---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHTS_GROUP_STATE

```c
// 0xD8D86CF6ABAE9BD1
void _SET_LIGHTS_GROUP_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15570",
 "calls": 286,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHTS_GROUP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: (hash, hash) queued as message 0x262; none of the 26 literal group/state hashes resolves in names-text; bracket SET_GLOBAL_BLOCK_CAN_BE_ACCESSED..SET_PARTICLE_FX_OVERRIDE rests on listing-guess _SET_LIGHTS_COLOR/INTENSITY_FOR_ENTITY"
}
```
