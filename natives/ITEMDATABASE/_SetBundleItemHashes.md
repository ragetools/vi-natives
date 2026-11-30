---
ns: ITEMDATABASE
aliases: ["_SET_BLIP_STYLE_GROUP"]
confidence: rage.tools estimate low
---
## _SET_BUNDLE_ITEM_HASHES

```c
// 0x81713D36EB4F689D
void _SET_BUNDLE_ITEM_HASHES(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2A70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ITEMDATABASE::_SET_BUNDLE_ITEM_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "On UI manager 149e24e00 (reset first): looks the hash up in a group table (+0x3188) and applies the style callback to each member; mode 1 of the shared.cs switch whose modes 0/2 call 0x85DB and 0xD06D"
}
```
