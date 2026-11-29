---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _RESET_RENDER_SETTING

```c
// 0xF87ECCFCBCE9C5B7
void _RESET_RENDER_SETTING(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11FB0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_RESET_RENDER_SETTING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> 1425d4820(DAT_149aae570, int) -> 1425d4840 then 1425d3e90; render module next to the 0x54BD constants; meaning unread"
}
```
