---
ns: MISC
aliases: ["_ON_EXIT_GAME_MODE"]
confidence: rage.tools estimate low
---
## _OVERRIDE_CURRENT_GAME_MODE_DATA

```c
// 0x4D96E0CBD540401B
void _OVERRIDE_CURRENT_GAME_MODE_DATA(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0F8C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_OVERRIDE_CURRENT_GAME_MODE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "unless 142afc5c0(rec[0]) holds, copies the 24-byte record into the game mode manager DAT_14aae3b70 +0x10c..+0x118; called from a game mode exit callback with &entry.f_5C"
}
```
