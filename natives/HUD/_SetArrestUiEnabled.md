---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_ARREST_UI_ENABLED

```c
// 0x48AD9944E854D3CD
void _SET_ARREST_UI_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF84E0",
 "calls": 29,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_ARREST_UI_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "byte DAT_14ab73228+0x3131 = arg; shared.cs law-incident UI state machine calls it with the same value it writes to a databinding bool"
}
```
