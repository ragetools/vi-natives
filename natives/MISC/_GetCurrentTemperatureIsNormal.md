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
 "estimate_evidence": "confidence:low: 142372270: weather float 0x14ab49f68 == 0; siblings 0x40221393 (<0, 140564400) and 9587 (>0); script: (<0 or ==0) and temperature<22 means cool"
}
```
