---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SET_SESSION_ID

```c
// 0xC6FD3C19A4EC27C8
void _TELEMETRY_SET_SESSION_ID(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB060",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SET_SESSION_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (guid, 2 cells) -> FUN_142638e90 -> FUN_1426383b0(7, guid, 0); scripts pass a Guid from 0x2C6B60F4 or 0x38C1AF68 when it is not empty; guess"
}
```
