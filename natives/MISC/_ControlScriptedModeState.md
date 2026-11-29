---
ns: MISC
confidence: rage.tools estimate low
---
## _CONTROL_SCRIPTED_MODE_STATE

```c
// 0x2BA2D5BE6349EA8C
void _CONTROL_SCRIPTED_MODE_STATE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C068F0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CONTROL_SCRIPTED_MODE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int 0/1, BOOL) -> 1439d1460: entry of the double-buffered array DAT_149099de0 (0x130 each, index 14909a04c): stores active byte +0x10 and index +0x14, BOOL false resets via 1439d0860 and index -1; vehicle program 0x7CCF416188A4BC1F only; subsystem unknown, placeholder that sorts after FE05"
}
```
