---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_EVENT_SET_INT64

```c
// 0xBA779A3EF147D6B7
void _TELEMETRY_EVENT_SET_INT64(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CACA0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_EVENT_SET_INT64",
 "estimate_confidence": "low",
 "estimate_evidence": "141730b90: event instance via 143dda010, field descriptor stride 0x50 must have type byte 3 (else assert), writes an 8-byte value; scripts set field 4 on an id from 0x4B19 (event create) after 0x7530 sets field 0"
}
```
