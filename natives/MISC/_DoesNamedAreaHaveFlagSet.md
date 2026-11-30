---
ns: MISC
aliases: ["DOES_LATEST_BRIEF_STRING_EXIST", "_DOES_KNOWN_AREA_HAVE_FLAG"]
confidence: rage.tools estimate low
---
## _DOES_NAMED_AREA_HAVE_FLAG_SET

```c
// 0x9A14672A29C1B934
BOOL _DOES_NAMED_AREA_HAVE_FLAG_SET(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BC97E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_DOES_NAMED_AREA_HAVE_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "looks up area by tag hash in hash map DAT_14ab5d230 (FUN_144f1f810), returns bit 4 of byte +0x61; script tests it on _TAG_GET_AREA before acting on the area; flag meaning unknown",
 "scripthook_vi_guess": "DOES_LATEST_BRIEF_STRING_EXIST",
 "scripthook_vi_confidence": "inferred-medium"
}
```
