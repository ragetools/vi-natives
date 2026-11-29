---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _REMOVE_PERSCHAR_OUTFIT

```c
// 0xE5F19E66941F1B31
void _REMOVE_PERSCHAR_OUTFIT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8F230",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_REMOVE_PERSCHAR_OUTFIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, bool) -> 145b76850(id, bool, 0); script passes 0x0E21C2761D0FB0EB(x, 0x3DB5F65A) and 1; word from the model estimate"
}
```
