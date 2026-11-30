---
ns: HUD
aliases: ["_SET_ATMOSPHERE_AUDIO_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_ARREST_ACTIVE

```c
// 0x803612909A30AB6B
void _SET_ARREST_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF8490",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_ARREST_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "stub-like setter: byte DAT_14ab73228+0x3132 = arg (siblings +0x3131 48AD, +0x3130 F3A4); every call passes 0 in the law-incident UI code next to a databinding bool; meaning unknown"
}
```
