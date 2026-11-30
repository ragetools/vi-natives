---
ns: HUD
aliases: ["_GET_IS_SETTING_ENABLED_3"]
confidence: rage.tools estimate low
---
## _GET_IS_PROGRESS_FEED_MISSION_ENABLED

```c
// 0x4DD86ACDC0807F1A
BOOL _GET_IS_PROGRESS_FEED_MISSION_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BEAA0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_GET_IS_PROGRESS_FEED_MISSION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f5ff0: user settings byte +0x37f AND master +0x37c; shared.story000 tests it together with 0x142630B5 before building a Hash(\"progress\") UI message. Sub-option noun is a guess."
}
```
