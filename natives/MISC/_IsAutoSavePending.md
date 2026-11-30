---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_AUTO_SAVE_PENDING

```c
// 0xCAF5A18E7A234107
BOOL _IS_AUTO_SAVE_PENDING();
```

## Return value

## Research
```json
{
 "rva": "0x0445F840",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_AUTO_SAVE_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "()->bool: savegame state 149df77c4 == 7, else an operation of type 0x12 queued in the same ring as 0F62; shared refuses to save while true; meaning of state 7 unknown"
}
```
