---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_ACTIVITY_SET_FIELD_INT

```c
// 0xC654E46B745EB5EB
void _TELEMETRY_ACTIVITY_SET_FIELD_INT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CACF0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_ACTIVITY_SET_FIELD_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle, index, value) -> FUN_143dda240: record by handle (FUN_143dda010 -> FUN_141921040, the store 0x629D uses), field stride 0x50, requires field type byte +0x4a == 2 else logs, then FUN_143dda110 stores; scripts set fields 9/10/11"
}
```
