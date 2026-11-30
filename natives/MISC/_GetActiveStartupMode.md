---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ACTIVE_STARTUP_MODE

```c
// 0x9083BA7FACB63D4C
BOOL _GET_ACTIVE_STARTUP_MODE();
```

## Return value

## Research
```json
{
 "rva": "0x03CD09A0",
 "calls": 78,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_ACTIVE_STARTUP_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1413afbc0 reads start-up flag byte 0x147453dbd: 1 if bit 0 or 2, else 2*bit 1; scripts compare the result with 1."
}
```
