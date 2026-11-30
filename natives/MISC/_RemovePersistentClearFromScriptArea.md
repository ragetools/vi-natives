---
ns: MISC
aliases: ["_REMOVE_CONTINUOUS_CLEAR_FROM_SCRIPT_AREA"]
confidence: rage.tools estimate low
---
## _REMOVE_PERSISTENT_CLEAR_FROM_SCRIPT_AREA

```c
// 0xC82C0A5EEAC6E363
void _REMOVE_PERSISTENT_CLEAR_FROM_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04460E80",
 "calls": 103,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_PERSISTENT_CLEAR_FROM_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "Same script-area resolver as 0x307E (_CLEAR_FROM_SCRIPT_AREA_CONTINUOUSLY), finds its type-0x98 extension, unlinks and destroys it; scripts call it where p2==0 instead of 0x307E"
}
```
