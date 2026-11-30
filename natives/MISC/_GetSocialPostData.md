---
ns: MISC
aliases: ["_GET_TABLE_DATA_RECORD"]
confidence: rage.tools estimate low
---
## _GET_SOCIAL_POST_DATA

```c
// 0x94072A1041DC457F
Any _GET_SOCIAL_POST_DATA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD3320",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_SOCIAL_POST_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash,&found) -> 10-cell record from the SwissTable at DAT_1492dfb90+0x20/+0x28 (0x60-byte entries), default DAT_1492dfed0; scripts then look up 0xCF39 with field f_4."
}
```
