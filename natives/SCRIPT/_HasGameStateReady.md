---
ns: SCRIPT
aliases: ["IS_ANY_SCRIPTED_TASK_ACTIVE"]
confidence: rage.tools estimate low
---
## _HAS_GAME_STATE_READY

```c
// 0xFC24FC11F934CD75
BOOL _HAS_GAME_STATE_READY();
```

## Return value

## Research
```json
{
 "rva": "0x044C02B0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "SCRIPT::_HAS_GAME_STATE_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1420f4590: global manager (FUN_1451cc760 singleton) +0x10 == 4; story state machine starts and resets on it; subsystem unidentified"
}
```
