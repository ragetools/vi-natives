---
ns: HUD
confidence: rage.tools estimate low
---
## _UI_PROMPT_GET_ACTIVE_PROMPT_TEXT

```c
// 0x3F87DCBC45A6BB22
Any _UI_PROMPT_GET_ACTIVE_PROMPT_TEXT();
```

## Return value

## Research
```json
{
 "rva": "0x0450AF20",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_UI_PROMPT_GET_ACTIVE_PROMPT_TEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> string: 1422d73a0 returns manager DAT_149e25800 +0xd70 (a string) when +0x200 != 0 and +0xf20 set, else null; gamemodes stores it and tests != 0; after 0x5DD5 and before HAS_HOLD_MODE_COMPLETED; meaning of the string guessed"
}
```
