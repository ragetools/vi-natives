---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_SET_FLAG

```c
// 0x86F40BC640AB7F07
void _TAG_SET_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468420",
 "calls": 378,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_SET_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_145c1b6a0 -> FUN_141e0b530(registry, nameHash, current script TLS+0x11b4, 6, bool): resolves the (name, script) record via +0x13058 and sets (FUN_14299da70) or clears (FUN_14299bbd0) bit 6 of record+0x38; the only other writer (FUN_142a08750) clears bit 2 of the same word; what bit 6 means is still unread, the TAG noun is the first pass's invention; sorts after the shipped _TAG"
}
```
