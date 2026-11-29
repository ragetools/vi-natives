---
ns: GRAPHICS
aliases: ["FORCE_EXPOSURE_READBACK"]
confidence: rage.tools estimate low
---
## _FORCE_STOP_POSTFX_BY_STACKHASH

```c
// 0x03A0BBFA38903B3D
void _FORCE_STOP_POSTFX_BY_STACKHASH(int p0);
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
 "estimate": "GRAPHICS::_FORCE_STOP_POSTFX_BY_STACKHASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: new call-site evidence: scripts call it as if (_ANIMPOSTFX_IS_STACKHASH_PLAYING(h)) 03A0(h), and right before _ANIMPOSTFX_PLAY_TAG of the next effect, so it ends a running postfx stack; core FUN_142910600(hash, 0x14) queues (hash, source 0x14, player); VI postfx natives sort by verb without an ANIMPOSTFX_ prefix and the bracket FORCE_ENTITY_AI_AND_ANIMATION_UPDATE..FREE_MEMORY_FOR_",
 "scripthook_vi_guess": "FORCE_EXPOSURE_READBACK",
 "scripthook_vi_confidence": "inferred-medium"
}
```
