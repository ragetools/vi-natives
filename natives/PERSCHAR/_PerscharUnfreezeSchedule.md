---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PERSCHAR_UNFREEZE_SCHEDULE

```c
// 0x2C6092785D4E7007
void _PERSCHAR_UNFREEZE_SCHEDULE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD3420",
 "calls": 38,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PERSCHAR_UNFREEZE_SCHEDULE",
 "estimate_confidence": "low",
 "estimate_evidence": "perschar index via resolver 140445600; clears *(rec+0x28)+0x41, the flag 0xFDDF sets; scripts call it on release, followed by _ENABLE_PERSISTENT_CHARACTER"
}
```
