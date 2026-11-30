---
ns: MISC
aliases: ["_TELEMETRY_ACTIVITY_SET_FIELD_UINT"]
confidence: rage.tools estimate low
---
## _TELEMETRY_EVENT_SET_UINT

```c
// 0x8BEF648E427E71EE
void _TELEMETRY_EVENT_SET_UINT(int p0, int p1, int p2);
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
 "estimate": "MISC::_TELEMETRY_EVENT_SET_UINT",
 "estimate_confidence": "low",
 "estimate_evidence": "Twin of 0xC654 requiring field type byte 4, 4-byte write; scripts set fields 1/6 with uint values, often after 0x629D; the unsigned type word is a guess"
}
```
