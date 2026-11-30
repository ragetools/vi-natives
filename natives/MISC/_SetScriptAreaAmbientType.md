---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPT_AREA_AMBIENT_TYPE

```c
// 0xF2B48E17ABB06A33
void _SET_SCRIPT_AREA_AMBIENT_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A760",
 "calls": 21,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_AREA_AMBIENT_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1cb70: area extensions 0x78 (+8) and 0x2d (+0x18) = hash, refreshes the area if either changed; scripts set a hash and later 0 on _TAG_GET_AREA results. The noun is a guess."
}
```
