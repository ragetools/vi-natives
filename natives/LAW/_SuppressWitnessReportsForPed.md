---
ns: LAW
confidence: rage.tools estimate low
---
## _SUPPRESS_WITNESS_REPORTS_FOR_PED

```c
// 0x69669A8B7D0EE1ED
void _SUPPRESS_WITNESS_REPORTS_FOR_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E92830",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SUPPRESS_WITNESS_REPORTS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e94e20 sets bit 24 of ped law component +0x10; always called right after 0x7B8D on the same ped; meaning unread; before _ENABLE_DISPATCH_LAW_2 (misordered) and _UNPAUSE_SCRIPT_TIMER"
}
```
