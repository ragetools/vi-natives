---
ns: GRAPHICS
aliases: ["FREE_MEMORY_FOR_LOW_QUALITY_PHOTO"]
confidence: rage.tools estimate low
---
## _FREE_MEMORY_FOR_PHOTO

```c
// 0x2FF1B85A20BAE9E1
void _FREE_MEMORY_FOR_PHOTO(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C089B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_FREE_MEMORY_FOR_PHOTO",
 "estimate_confidence": "low",
 "estimate_evidence": "looks the id up in photo manager DAT_14ab730b8 (400-byte buckets) and releases its entries (1425e2010); reaches 1428c0f40, shared only with FREE_MEMORY_FOR_HIGH_QUALITY_PHOTO; called from an async task's release method"
}
```
