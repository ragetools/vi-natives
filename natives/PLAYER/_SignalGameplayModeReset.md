---
ns: PLAYER
aliases: ["_SHOW_HUD_PROGRESS_COMPLETE"]
confidence: rage.tools estimate low
---
## _SIGNAL_GAMEPLAY_MODE_RESET

```c
// 0xB8FF9C2BD602D457
void _SIGNAL_GAMEPLAY_MODE_RESET();
```

## Research
```json
{
 "rva": "0x044C4090",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_SIGNAL_GAMEPLAY_MODE_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444ed500: broadcasts message type 3 value 1 on bus DAT_149e24ba0 (FUN_1458fb060); one call once a held progress stays complete for 500 ms; meaning a guess"
}
```
