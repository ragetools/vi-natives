---
ns: LAW
confidence: rage.tools estimate low
---
## _SUPPRESS_WITNESS_REPORTS_FOR_PED

```c
// 0x69669A8B7D0EE1ED
void _SUPPRESS_WITNESS_REPORTS_FOR_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E92830",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SUPPRESS_WITNESS_REPORTS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Same law component as 0x7B8D, sets/clears bit 24 of +0x10; always called right after 0x7B8D on the same ped with the same toggle; exact meaning of the bit unread."
}
```
