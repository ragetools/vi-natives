---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_SETTING_ENABLED_4

```c
// 0xA190A50FF5C54423
BOOL _GET_IS_SETTING_ENABLED_4();
```

## Return value

## Research
```json
{
 "rva": "0x044BEAF0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_SETTING_ENABLED_4",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f5fc0: user settings byte +0x382 AND master +0x37c; shared.story000 returns unless both 0x142630B5 and this hold, then counts COLLECTABLE_GET_NUM_FOUND (a collectable progress notification toggle, guessed); fourth of the run"
}
```
