---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_UI_SETTING_ENABLED

```c
// 0xADC73992A7F4D4D9
BOOL _GET_IS_UI_SETTING_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BECB0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_UI_SETTING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f5f30: user settings byte +0x378; gamemodes posts a type-168, 7500 ms UI message only when true; sorts after GET_IS_TASK_ACTIVE and before GET_ITEM_INTERACTION_ITEM_ID (GTA V's GET_IS_USING_* profile getters sit in the same gap)"
}
```
