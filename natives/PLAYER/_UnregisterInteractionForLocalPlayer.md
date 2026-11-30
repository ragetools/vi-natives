---
ns: PLAYER
aliases: ["_UNREGISTER_INTERACTION_DISPLAY_BLIP"]
confidence: rage.tools estimate low
---
## _UNREGISTER_INTERACTION_FOR_LOCAL_PLAYER

```c
// 0xA39FA4DD3F91F338
void _UNREGISTER_INTERACTION_FOR_LOCAL_PLAYER(int p0);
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
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_FOR_LOCAL_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d1b0: local player-info +0x1090 object, builds a descriptor from the blip (FUN_142822bf0) and removes it under lock +0xd48 (FUN_142823b30); shared calls it when no player is given, else 0xFFE8(player, blip)."
}
```
