---
ns: PED
aliases: ["DOES_LATEST_BRIEF_STRING_EXIST"]
confidence: rage.tools estimate low
---
## _DOES_KNOWN_AREA_HAVE_FLAG

```c
// 0x9A14672A29C1B934
BOOL _DOES_KNOWN_AREA_HAVE_FLAG(int p0);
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
 "estimate": "PED::_DOES_KNOWN_AREA_HAVE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (area id) -> bool: script area by id FUN_144f1f810, returns bit 4 of byte +0x61; 1 call; sorts DOES_GROUP_EXIST < it < DOES_NAVMESH_BLOCKING_OBJECT_EXIST, words are placeholders",
 "scripthook_vi_guess": "DOES_LATEST_BRIEF_STRING_EXIST",
 "scripthook_vi_confidence": "inferred-medium"
}
```
