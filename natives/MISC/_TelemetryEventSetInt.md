---
ns: MISC
aliases: ["_TELEMETRY_ACTIVITY_SET_FIELD_INT"]
confidence: rage.tools estimate low
---
## _TELEMETRY_EVENT_SET_INT

```c
// 0xC654E46B745EB5EB
void _TELEMETRY_EVENT_SET_INT(int p0, int p1, int p2);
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
 "estimate": "MISC::_TELEMETRY_EVENT_SET_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "Twin of 0xBA77: same event instance lookup (143dda010), field type byte must be 2, writes a 4-byte value; scripts set fields 9/11 with ints such as 0/2"
}
```
