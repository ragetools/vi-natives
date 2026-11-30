---
ns: GRAPHICS
aliases: ["FORCE_EXPOSURE_READBACK", "_FORCE_STOP_POSTFX_BY_STACKHASH"]
confidence: rage.tools estimate low
---
## _FORCE_FINISH_ANIMPOSTFX

```c
// 0x03A0BBFA38903B3D
void _FORCE_FINISH_ANIMPOSTFX(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C088B0",
 "calls": 159,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_FORCE_FINISH_ANIMPOSTFX",
 "estimate_confidence": "low",
 "estimate_evidence": "queues a request (0x50-byte entries, 16 sub-objects) under lock 14ab76158 for the hash; scripts call it as if (_ANIMPOSTFX_IS_STACKHASH_PLAYING(h)) this(h) else _ANIMPOSTFX_STOP_STACKHASH_POSTFX(h), so it ends a running postfx",
 "scripthook_vi_guess": "FORCE_EXPOSURE_READBACK",
 "scripthook_vi_confidence": "inferred-medium"
}
```
