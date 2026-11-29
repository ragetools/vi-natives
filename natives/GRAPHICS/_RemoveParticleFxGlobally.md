---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _REMOVE_PARTICLE_FX_GLOBALLY

```c
// 0x4660FB5C51610A71
void _REMOVE_PARTICLE_FX_GLOBALLY();
```

## Research
```json
{
 "rva": "0x03C11430",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_REMOVE_PARTICLE_FX_GLOBALLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk 1433741e0: 144f11d80 visits every live record (bitmask +0x440/+0x480 of DAT_14a92ea20, 0x10a0-byte records at DAT_14a92ea38) with callback 143374220; gamemodes calls it before REMOVE_SHOCKING_EVENT_SPAWN_BLOCKING_AREAS and CLEAR_AREA on a teleport; what the records are is unread"
}
```
