---
ns: HUD
confidence: rage.tools estimate low
---
## _UI_PROMPT_RESET_CACHE

```c
// 0x27700F1680C9B2A3
void _UI_PROMPT_RESET_CACHE();
```

## Research
```json
{
 "rva": "0x0450B690",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_UI_PROMPT_RESET_CACHE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): thunk 145b4afc0 resets global set DAT_147bc4720 (141adbc10) and frees the 12-byte entry array DAT_147bc47a0/479c; shared calls it with 0x85A1 when no save operation is pending; between _UI_PROMPT_IS_VALID and SET_ALLOWED_ACTION; subsystem unproven"
}
```
