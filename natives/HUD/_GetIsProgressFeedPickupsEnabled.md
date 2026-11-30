---
ns: HUD
aliases: ["_GET_IS_SETTING_ENABLED_4"]
confidence: rage.tools estimate low
---
## _GET_IS_PROGRESS_FEED_PICKUPS_ENABLED

```c
// 0xA190A50FF5C54423
BOOL _GET_IS_PROGRESS_FEED_PICKUPS_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BEAF0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_GET_IS_PROGRESS_FEED_PICKUPS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f5fc0: user settings byte +0x382 AND master +0x37c; shared.story000 returns unless 0x142630B5 and this hold, then counts collectables found for a progress message (collectable progress toggle, guessed)."
}
```
