---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SET_ACTIVITY_REASON

```c
// 0x8AD855D3DD3A1589
void _TELEMETRY_SET_ACTIVITY_REASON(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CAE80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SET_ACTIVITY_REASON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 14263a1e0 stores it in DAT_1476d1888 (read only by 140ca4dd0); scripts pass joaat \"forced\" 0xECF3E9E3 as the default; meaning of the value guessed"
}
```
