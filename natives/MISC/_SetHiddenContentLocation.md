---
ns: MISC
aliases: ["_SET_LOCATION_SECONDARY_FLAG"]
confidence: rage.tools estimate low
---
## _SET_HIDDEN_CONTENT_LOCATION

```c
// 0x4B5929AFD4A6BC22
void _SET_HIDDEN_CONTENT_LOCATION(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD75F0",
 "calls": 282,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_HIDDEN_CONTENT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "per-script record then finds the hash in content-location table 0x149e25070 and sets flag 2 of the entry (0x141622710) and marks it dirty; same location hashes as 0x65F4; scripts clear it in cleanup loops. Flag meaning guessed."
}
```
