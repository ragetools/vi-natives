---
ns: GRAPHICS
aliases: ["_RESET_RENDER_SETTING"]
confidence: rage.tools estimate low
---
## _RESET_RENDER_SETTINGS_FOR_VOLUME

```c
// 0xF87ECCFCBCE9C5B7
void _RESET_RENDER_SETTINGS_FOR_VOLUME(int p0);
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
 "estimate": "GRAPHICS::_RESET_RENDER_SETTINGS_FOR_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "(volume): removes the 0x50-byte entry keyed by the id from render settings object 149aae570 (1425d4840, count +0x4c) and recomputes the enable byte 148528165. Scripts call it just before DELETE_VOLUME of the same volume."
}
```
