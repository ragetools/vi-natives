---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ITEM_VARIANT_FOR_CHARACTER

```c
// 0xB33E8AB4585E4033
int _GET_ITEM_VARIANT_FOR_CHARACTER(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CD30F0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_ITEM_VARIANT_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, character, type) -> hash or -1: type 3 -> 142f74850, 2 -> 142f74710, 1 -> 142f745d0, the cores of 0x2942/0x89E6/0x1AAA (indexes +0x68/+0x50/+0x38 of DAT_1492dfb80, member whose record +0x2c is the character); gamemodes loops type 1..3 and looks the result up with 0x85CF; must sort before _GET_OBJECT_FROM_DOOR_HASH, so not a PACKED_STAT name"
}
```
