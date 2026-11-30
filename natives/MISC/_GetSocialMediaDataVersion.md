---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SOCIAL_MEDIA_DATA_VERSION

```c
// 0xC632EEABCBB403C9
int _GET_SOCIAL_MEDIA_DATA_VERSION();
```

## Return value

## Research
```json
{
 "rva": "0x03CD32D0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_SOCIAL_MEDIA_DATA_VERSION",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns DAT_1492dfb90+4; shared.cs caches it and rebuilds its per-record array (sized by 0xE03A) when the value changes, so a data version/generation counter."
}
```
