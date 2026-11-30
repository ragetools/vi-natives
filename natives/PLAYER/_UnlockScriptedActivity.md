---
ns: PLAYER
aliases: ["_UNFLAG_ALL_SCRIPT_ACTIVITY"]
confidence: rage.tools estimate low
---
## _UNLOCK_SCRIPTED_ACTIVITY

```c
// 0xEEBFB3D7E307FE5E
void _UNLOCK_SCRIPTED_ACTIVITY();
```

## Research
```json
{
 "rva": "0x0450A500",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_UNLOCK_SCRIPTED_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d350: looks up hash 0x61804A0B in table 0x14abcc548 and sends message 0x37 with that id through vfunc +0xa8 of the FUN_140a54d90 manager; shared calls it when an awaited request fails."
}
```
