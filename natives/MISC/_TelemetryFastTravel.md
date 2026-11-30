---
ns: MISC
aliases: ["TELEMETRY_FAST_TRAVEL"]
confidence: rage.tools estimate low
---
## _TELEMETRY_FAST_TRAVEL

```c
// 0x316D9E331851B805
void _TELEMETRY_FAST_TRAVEL(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CAD90",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_FAST_TRAVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Passes only the second cell to the travel-mode tracker SharedBy9_TelemetryMoveSetMode(0,0,reason,0,0), ending the current move segment; scripts always pass joaat fasttravel with stop/0/0xBE280E1F"
}
```
