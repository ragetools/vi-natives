---
ns: MISC
aliases: ["_REMOVE_AMBIENT_AREA_EXTENSION"]
confidence: rage.tools estimate low
---
## _REMOVE_AMBIENT_AREA_RESTRICTION

```c
// 0x33E6427C2AD626D6
void _REMOVE_AMBIENT_AREA_RESTRICTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045054B0",
 "calls": 63,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_AMBIENT_AREA_RESTRICTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144513630 resolves the script area, finds its extension of type 5 (FUN_144f93d60) and when byte +0x88 == 1 unlinks and destroys it; 63 calls pass SCRIPT._TAG_GET_AREA results."
}
```
