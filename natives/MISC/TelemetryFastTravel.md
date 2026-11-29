---
ns: MISC
confidence: rage.tools estimate low
---
## TELEMETRY_FAST_TRAVEL

```c
// 0x316D9E331851B805
void TELEMETRY_FAST_TRAVEL(unsigned int p0, int p1);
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
 "estimate": "MISC::TELEMETRY_FAST_TRAVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: RDR2 name; (unused, reasonHash) -> 141baf210(0, 0, hash): the travel-mode tracker that sends metric \"MOVE_OVER\" (vtable 0x146203c10) ends the current segment with a reason; every call passes joaat \"fasttravel\" (0x2DA954C0) as the ignored first argument with \"stop\"/0xBE280E1F/0; only list name in the bracket, behaviour only loosely matches"
}
```
