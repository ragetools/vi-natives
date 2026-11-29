---
ns: MISC
confidence: rage.tools estimate low
---
## _ACTIVATE_SCRIPT_AREA

```c
// 0x4C47CBFF01301B5A
void _ACTIVATE_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C18720",
 "calls": 161,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_ACTIVATE_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: adds an empty extension of type 0xd (vtable 146323980) to the area and refreshes it; 0x5620AB87BC663474 removes the same extension; what 0xd does is unread; the 0x3c18720 run has no anchor outside the first pass's own names"
}
```
