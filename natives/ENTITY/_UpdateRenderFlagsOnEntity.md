---
ns: ENTITY
aliases: ["USE_FOOTSTEP_SCRIPT_SWEETENERS"]
confidence: rage.tools estimate low
---
## _UPDATE_RENDER_FLAGS_ON_ENTITY

```c
// 0xAE2EBD5AE0226149
void _UPDATE_RENDER_FLAGS_ON_ENTITY(Ped p0, int p1, Hash p2);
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
 "estimate_evidence": "Entity extension looked up by index; if flag +0x6d&0x40 sets +0x6f bit7=(value!=-1), +0x70=value, then refresh via the slot writer B385/8322 use; scripts call (e,0,0) on reset beside B385(e,0,-1). Not audio as modpapi guessed.",
 "scripthook_vi_guess": "USE_FOOTSTEP_SCRIPT_SWEETENERS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
