---
ns: HUD
aliases: ["_GET_IS_SETTING_ENABLED_5"]
confidence: rage.tools estimate low
---
## _GET_IS_PROGRESS_FEED_SKILLS_ENABLED

```c
// 0xD6634C05C27530A1
BOOL _GET_IS_PROGRESS_FEED_SKILLS_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BEB40",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_GET_IS_PROGRESS_FEED_SKILLS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f5f90: user settings byte +0x380 AND master +0x37c; meditationminigame and discoverables return before posting a progress UI message when false. Sub-option noun is a guess."
}
```
