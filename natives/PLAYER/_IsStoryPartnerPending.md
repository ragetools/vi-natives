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
 "estimate_evidence": "Returns player manager byte +0x13d, next to +0x13c read by _IS_SWITCH_PARTNER_ACTIVE; one call in story000 cleanup when flag 4 is set, result unused; what the flag means is unknown."
}
```
