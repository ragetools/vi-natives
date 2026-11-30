---
ns: MISC
aliases: ["_RELEASE_OUTFIT_REQUEST"]
confidence: rage.tools estimate low
---
## _RELEASE_REQUEST_HANDLE

```c
// 0x73D9CF64D8561193
void _RELEASE_REQUEST_HANDLE(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8EEA0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_RELEASE_REQUEST_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "takes the 12-byte handle 0xF271 returns; under lock 0x147895a98 (beside the outfit-collection lock) finds it in map 0x147895a28 and releases by type flags; scripts call it when handle[0]!=0 on cancel/cleanup"
}
```
