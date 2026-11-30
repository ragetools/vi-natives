---
ns: GRAPHICS
aliases: ["_REQUEST_ASSET_LOADED_CHECK"]
confidence: rage.tools estimate low
---
## _REQUEST_BOTH_PHOTO_VARIANTS

```c
// 0x3F61A01D97F4E87F
BOOL _REQUEST_BOTH_PHOTO_VARIANTS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C11870",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_REQUEST_BOTH_PHOTO_VARIANTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the hash up twice in table 0x1478cce70 (flag bit 8 clear and set), requests each through 142895d00 (type 9) and returns whether both resolve; scripts call it on queued ids and act when TRUE."
}
```
