---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_STORY_PARTNER_PENDING

```c
// 0xAAA541CDE20D92EE
BOOL _IS_STORY_PARTNER_PENDING();
```

## Return value

## Research
```json
{
 "rva": "0x04503C40",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_STORY_PARTNER_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: thunk FUN_145ebd2c0 returns player manager byte +0x13d, next to +0x13c (_IS_SWITCH_PARTNER_ACTIVE); one call, as a statement, in story000 cleanup when flag 4 is set; field meaning unknown"
}
```
