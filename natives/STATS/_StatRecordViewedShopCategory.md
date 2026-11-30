---
ns: STATS
aliases: ["_STAT_VIEWED_SHOP_CATEGORY"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_VIEWED_SHOP_CATEGORY

```c
// 0x96EBBC979964A1E8
void _STAT_RECORD_VIEWED_SHOP_CATEGORY(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044647A0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_VIEWED_SHOP_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts a one-int stats event via 1433316c0; shared shop browser passes 0xD96BFFE7, Hash(vehicle), All, Clothing category hashes when a category is opened."
}
```
