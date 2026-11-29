---
ns: MISC
confidence: rage.tools estimate low
---
## _QUERY_SCRIPT_AREA_AT_COORDS

```c
// 0x10117A64433BD4FA
BOOL _QUERY_SCRIPT_AREA_AT_COORDS(Vector3 p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04504890",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_QUERY_SCRIPT_AREA_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Vector3, type < 10, &out) -> bool: FUN_141702a90 finds the script area at the coords for the type, FUN_144f93d60 finds its extension 0x91 (area +0x24/+0x28 list), FUN_1413be3e0 writes {area id +0x14, extension fields} to out; scripts pass the player's coords with types 1/3/4 and feed out.f_0 to 0x0679B1B4/0xFB7FCD58 (children of the area); between 0xD4CB and the REGISTER_ run"
}
```
