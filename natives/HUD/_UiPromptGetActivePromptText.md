---
ns: HUD
confidence: rage.tools exe-ghidra-consensus
---
## _UI_PROMPT_GET_ACTIVE_PROMPT_TEXT

```c
// 0x3F87DCBC45A6BB22
const char* _UI_PROMPT_GET_ACTIVE_PROMPT_TEXT();
```

## Return value

## Research
```json
{
 "rva": "0x0450AF20",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> 1422d73a0 returns manager 149e25800 +0xd70 string when +0x200 and +0xf20 are set, wrapped into a localized text (CreateLocalizedText helper), else null; gamemodes stores it and tests null; sits between prompt EndRegistration and HasHoldModeCompleted | blind second reading: _UI_PROMPT_GET_ACTIVE_CONTEXT"
}
```
