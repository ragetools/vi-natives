---
ns: GRAPHICS
aliases: ["_RESET_POSTFX_STACK"]
confidence: rage.tools estimate low
---
## _RESET_PRESET_STATE

```c
// 0xC46319F18F5AA1F3
void _RESET_PRESET_STATE(int p0);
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
 "estimate": "GRAPHICS::_RESET_PRESET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash): murmur-hashes the key into the swiss table DAT_1475289b8/c0 (module 1423d2) and resets that record; the all-records reset is 0xC175. 89 calls pass constant hashes at camera/scene cleanup; subject guessed."
}
```
