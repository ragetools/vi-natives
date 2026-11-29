---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _RESET_PERSCHAR_POOL

```c
// 0x26786801348803FD
void _RESET_PERSCHAR_POOL();
```

## Research
```json
{
 "rva": "0x04BD5320",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PERSCHAR::_RESET_PERSCHAR_POOL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk 142859320: walks pool DAT_14a9ec8f0 and 1478b0dd0, resets every live entry whose record +0x112 == 1 (142857bc0); shared calls it before re-reading the jason/lucia perschar peds; must sort < 0x2EE5 < _RESET_PERSCHAR_SCHEDULE, so not RESET_PERSCHARS"
}
```
