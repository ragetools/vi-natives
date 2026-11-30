---
ns: HUD
aliases: ["_GET_IS_SETTING_ENABLED_1"]
confidence: rage.tools estimate low
---
## _GET_IS_PROGRESS_FEED_ACTIVITY_ENABLED

```c
// 0x4D0BFDB9EB2EF3F4
BOOL _GET_IS_PROGRESS_FEED_ACTIVITY_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BEA00",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_GET_IS_PROGRESS_FEED_ACTIVITY_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f6040: user settings byte +0x384 AND master +0x37c (the byte 0x142630B5 returns); gamemodes returns before posting a message when false. First of seven settings getters in this run; sub-option noun is a guess."
}
```
