---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_UI_SCRIPT_CALLBACK

```c
// 0x2FF1727E1E30FCCF
void _SET_UI_SCRIPT_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CCE90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_UI_SCRIPT_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delegate) -> 1444d0f70 -> 142359a80 on DAT_149e24df8 keyed by the calling thread (TLS +0x348); one site registers func_02390B after creating a global UI object"
}
```
