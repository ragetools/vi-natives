---
ns: SCRIPT
aliases: ["ENABLE_SCRIPTED_TASK_DEBUG"]
confidence: rage.tools estimate low
---
## _ENABLE_SCRIPTED_GAME_MODE

```c
// 0x105C32C8D8DF39C0
void _ENABLE_SCRIPTED_GAME_MODE();
```

## Research
```json
{
 "rva": "0x044BDD60",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_ENABLE_SCRIPTED_GAME_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "stub-like: only sets the global byte *0x149e24dc8 = 1; one call at the start of a gamemodes.cs method; meaning of the flag not read"
}
```
