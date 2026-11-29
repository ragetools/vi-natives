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
 "estimate_evidence": "confidence:low: 145f360c0: DAT_14ab73228 byte +0x3131 = arg (siblings +0x3130 F3A4, +0x3128 0xBCE56FD471D1867C); the shared.cs law-incident UI state machine writes databinding bools around it; noun from context only"
}
```
