---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_INTERACTION_DISPLAY_BLIP

```c
// 0xA39FA4DD3F91F338
void _UNREGISTER_INTERACTION_DISPLAY_BLIP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A730",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_DISPLAY_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (blip) -> FUN_14450d1b0: local player-info +0x1090 object (FUN_145542460), FUN_142822bf0 then FUN_142823b30 remove the blip; 0xFFE8FBF09FF2555D (player, blip) calls the same core; shared uses this one when the blip exists and no owner is given; sorts between 0x1398 and 0xD00B"
}
```
