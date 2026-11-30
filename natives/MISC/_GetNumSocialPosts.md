---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NUM_SOCIAL_POSTS

```c
// 0xE03A741D5FC683BB
int _GET_NUM_SOCIAL_POSTS();
```

## Return value

## Research
```json
{
 "rva": "0x03CD28A0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUM_SOCIAL_POSTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns DAT_1492dfb90+0x24, the element count of the record SwissTable that 0x9407 probes; shared.cs sizes its per-record array with it and rebuilds it when 0xC632 (data version) changes."
}
```
