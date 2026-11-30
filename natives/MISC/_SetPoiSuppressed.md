---
ns: MISC
aliases: ["_SET_UNAVAILABLE_FLAG_OF_CONTENT_LOCATION"]
confidence: rage.tools estimate low
---
## _SET_POI_SUPPRESSED

```c
// 0x4FE6BB85FEA33ED6
void _SET_POI_SUPPRESSED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8AA0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_POI_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, bool): 0x143cdc770 finds the 0xD0 entry of location table 0x149e25070 and toggles flag bit 1 (+0x10) then notifies listeners, the flag-1 path of F704; gamemodes sets 0 when an unlock is unlocked, 1 otherwise."
}
```
