---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_ACTIVITY_SET_FIELD_UINT

```c
// 0x8BEF648E427E71EE
void _TELEMETRY_ACTIVITY_SET_FIELD_UINT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CAD40",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_ACTIVITY_SET_FIELD_UINT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle, index, value) -> FUN_1414d8820: the twin of 0xC654 requiring field type 4; scripts set fields 1/2/3/5/6; the type word is a guess"
}
```
