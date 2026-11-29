---
ns: VOLUME
confidence: rage.tools estimate low
---
## _SET_VOLUME_FLAG

```c
// 0x6879640220779097
unsigned int _SET_VOLUME_FLAG(int p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x0446A4C0",
 "calls": 234,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VOLUME::_SET_VOLUME_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14446b150(area, flag <= 24, bool): area via FUN_144f1f810, request 1<<flag queued on DAT_14ab5ce68 with the owning script thread id, returns the request id; same builder as E1B0 without the remove byte; after SET_FOCUS_POS_AND_VEL; noun VOLUME vs SCRIPT_AREA still open"
}
```
