---
ns: GRAPHICS
aliases: ["_APPLY_FLOCK_SUPPRESSION"]
confidence: rage.tools estimate low
---
## _ANIMPOSTFX_SUSPEND_ENTITY_EFFECTS

```c
// 0x36A2FD5E51462329
void _ANIMPOSTFX_SUSPEND_ENTITY_EFFECTS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C05770",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ANIMPOSTFX_SUSPEND_ENTITY_EFFECTS",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): writes global byte 0x14ab76778, which a per-frame update reads to skip its pass over list 0x14ab76268, next to the postfx entity list. Scripts set 1/0 in task enter/exit pairs."
}
```
