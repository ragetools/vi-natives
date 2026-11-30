---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _OVERRIDE_PROP_VISIBILITY_GROUP_ITEM

```c
// 0xB8D9D4CC1D4995AA
void _OVERRIDE_PROP_VISIBILITY_GROUP_ITEM(Hash p0, Hash p1, BOOL p2);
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
 "estimate_evidence": "finds the item in the 0x20-byte table DAT_1475289a0, the group via 141616bc0 in DAT_147528990, and sets bit 0 of byte +0x14 of the group's matching 0x18-byte entries; clubtowerblock toggles two items of one group"
}
```
