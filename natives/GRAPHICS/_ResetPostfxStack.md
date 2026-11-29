---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _RESET_POSTFX_STACK

```c
// 0xC46319F18F5AA1F3
void _RESET_POSTFX_STACK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11ED0",
 "calls": 90,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_RESET_POSTFX_STACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 1423d2350 looks the hash up in a swiss table at DAT_1475289b8/c0; callers pass hashes (0x2FAA3343, 0x4E8A074A, 0xADD31511) at camera/scene cleanup next to DESTROY_CAM; meaning unread; bracket RESET_PARTICLE_FX_OVERRIDE..SAVE_HIGH_QUALITY_PHOTO"
}
```
