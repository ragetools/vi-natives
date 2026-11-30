---
ns: ITEMDATABASE
aliases: ["_SET_BLIP_STYLE_TAG"]
confidence: rage.tools estimate low
---
## _SET_CATALOG_ITEM_HASH

```c
// 0xD06D42772CD2D365
void _SET_CATALOG_ITEM_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2AC0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ITEMDATABASE::_SET_CATALOG_ITEM_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "On UI manager 149e24e00 (reset first): looks the hash up in table +0xc80 and applies one style callback; mode 2 of the same shared.cs switch as 0x8171 and 0x85DB; noun a guess"
}
```
