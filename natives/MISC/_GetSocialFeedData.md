---
ns: MISC
aliases: ["_GET_SHARED_DATA_RECORD"]
confidence: rage.tools estimate low
---
## _GET_SOCIAL_FEED_DATA

```c
// 0xCF39A624A3C86232
Any _GET_SOCIAL_FEED_DATA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD3270",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_SOCIAL_FEED_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash,&found) -> 7-cell record from sorted 0x40-byte entries at DAT_1492dfb90+0x10, default DAT_1492dfe98; keys come from 0xB7C4 lists and from field f_4 of 0x9407 records (the owner of a post)."
}
```
