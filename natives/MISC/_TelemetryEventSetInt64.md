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
 "estimate_evidence": "confidence:low: (id, fieldIndex, int64) -> 141730ba0: same instance lookup, field type must be 3; scripts set field 4 to 0 or to the 64-bit value of 0x7BF1; siblings 0xC654 (type 2) and 0x8BEF (type 4) follow"
}
```
