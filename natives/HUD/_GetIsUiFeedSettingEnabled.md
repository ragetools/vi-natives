---
ns: HUD
aliases: ["_GET_IS_UI_SETTING_ENABLED"]
confidence: rage.tools estimate low
---
## _GET_IS_UI_FEED_SETTING_ENABLED

```c
// 0xADC73992A7F4D4D9
BOOL _GET_IS_UI_FEED_SETTING_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BECB0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_GET_IS_UI_FEED_SETTING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f5f30: user settings byte +0x378 (same settings object as the progress toggles); gamemodes posts a type-168, 7500 ms UI message only when true. Which option it is is unknown."
}
```
