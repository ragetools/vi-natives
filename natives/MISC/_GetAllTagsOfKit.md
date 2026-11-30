---
ns: MISC
aliases: ["_GET_ALL_TAGGED_HASHES"]
confidence: rage.tools estimate low
---
## _GET_ALL_TAGS_OF_KIT

```c
// 0x1BA1123A4512B84D
BOOL _GET_ALL_TAGS_OF_KIT(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E84A90",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ALL_TAGS_OF_KIT",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns false for 0; looks the hash up in the kit table (the _DOES_KIT_EXIST core), checks several tag sets and copies its non-zero hash list into the script array. Scripts iterate the kits of an outfit and then each returned hash."
}
```
