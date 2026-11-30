---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ALL_SCRIPT_AREAS_DISABLED

```c
// 0x0888FECCDB7E6084
void _SET_ALL_SCRIPT_AREAS_DISABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1A450",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_ALL_SCRIPT_AREAS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1dc60: stores a global byte (0x14751aa90) and marks the system dirty when it changes; the same byte and the area set of 0x6C84/0xED7D feed one check; scripts set 1 during a sequence and 0 on cleanup."
}
```
