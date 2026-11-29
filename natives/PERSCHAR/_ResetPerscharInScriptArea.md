---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _RESET_PERSCHAR_IN_SCRIPT_AREA

```c
// 0xF7502F4A60B3D0A0
void _RESET_PERSCHAR_IN_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD52D0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_RESET_PERSCHAR_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (area hash) -> thunk 142859400: 14019bad0 finds the script area, extension 0x7F (144f93d60) is a list of perschar ids, calls 141110f60 (0x0AAD's core) on each; called after _FORCE_SPAWN_PERSCHAR with 0x2AD1AA1E"
}
```
