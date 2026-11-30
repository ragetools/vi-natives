---
ns: MISC
aliases: ["GET_DEBUG_FLAG"]
confidence: rage.tools estimate low
---
## _GET_DESIGNATED_ENTRY_ID

```c
// 0xD4FA814DA5711897
int _GET_DESIGNATED_ENTRY_ID();
```

## Return value

## Research
```json
{
 "rva": "0x03E851E0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_DESIGNATED_ENTRY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns an int from manager 1498f80b8: its current object's +0x20, else the first element of its list at +0x18, else 0. One story-mode caller checks it is nonzero. Subsystem unknown."
}
```
