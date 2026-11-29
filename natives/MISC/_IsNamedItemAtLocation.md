---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_NAMED_ITEM_AT_LOCATION

```c
// 0x7A09D1B9D71BABC0
BOOL _IS_NAMED_ITEM_AT_LOCATION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD4560",
 "calls": 35,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_NAMED_ITEM_AT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, hash) -> location table FUN_142f04fe0 record +8, visitor FUN_144dd1a60 with predicate 0x142efef70: any item whose +0x10 -> +0x18 equals the hash; scripts pass p->f_88 (a location) and literal hashes; must sort after 0xC214 and before 0x2DA7, and IS_LOCATION_* is ruled out by _IS_LOCKED_DOOR"
}
```
