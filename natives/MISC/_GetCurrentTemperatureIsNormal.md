---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_TEMPERATURE_IS_NORMAL

```c
// 0x8633229BB9084E2F
BOOL _GET_CURRENT_TEMPERATURE_IS_NORMAL();
```

## Return value

## Research
```json
{
 "rva": "0x03E85080",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_TEMPERATURE_IS_NORMAL",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns weather float 14ab49f68 == 0 (vcmpss eq); siblings 4022 (< 0) and 9587 (> 0). Story script: (4022 or 8633) and value < 22 means cool."
}
```
