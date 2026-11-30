---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_STARTUP_SEQUENCE_PENDING

```c
// 0xF8878CED629208B4
BOOL _IS_STARTUP_SEQUENCE_PENDING();
```

## Return value

## Research
```json
{
 "rva": "0x03E93630",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_STARTUP_SEQUENCE_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns the byte 0x1498F84AA, set while a startup state machine waits in step 1 and cleared at step 2; scripts skip their work while it is true."
}
```
