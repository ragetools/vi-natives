---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SET_HASH

```c
// 0xB925DED879B99E58
void _TELEMETRY_SET_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CAED0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SET_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> FUN_145a4cfc0: DAT_149e24d98 +0x128 through FUN_141cedaf0 (the object whose +0x1C0 the suspect TIMERA pair reads); scripts pass 0xC1D950A4; guess"
}
```
