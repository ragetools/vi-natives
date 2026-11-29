---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_SESSION_RESET

```c
// 0x63EE61069DF5807A
void _STAT_SESSION_RESET();
```

## Research
```json
{
 "rva": "0x04464550",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_STAT_SESSION_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 143330330: service 0x14a922f98 vfunc +0x30 sub-object (the one 0xA0384CDF/0x382F441F use) vfunc +0xF8; called in the arrest (0x2935D83F) flow"
}
```
