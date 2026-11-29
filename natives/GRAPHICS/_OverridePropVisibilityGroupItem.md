---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _OVERRIDE_PROP_VISIBILITY_GROUP_ITEM

```c
// 0xB8D9D4CC1D4995AA
void _OVERRIDE_PROP_VISIBILITY_GROUP_ITEM(unsigned int p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C0F970",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_OVERRIDE_PROP_VISIBILITY_GROUP_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, item hash, BOOL): thunk 1421be660 finds the item in the 0x20-byte table DAT_1475289a0 (+0x10 == hash), the group via 141616bc0 (hash map DAT_1475289f0 over the 0x30-byte tree DAT_147528990) and recurses through the children (1421be6d0); clubtowerblock toggles two items of group 0x0E473B97; 0xC175 resets the same tree; noun guessed"
}
```
