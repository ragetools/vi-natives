---
ns: HUD
confidence: rage.tools estimate low
---
## _RELEASE_UI_VIDEO

```c
// 0xD4B70328274D099E
void _RELEASE_UI_VIDEO(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD250",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_RELEASE_UI_VIDEO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (videoHash) -> 1444d0ef0 -> 142262bb0 on DAT_147528458: finds the entry and releases it for the calling thread; scripts call it in cleanup when the video was requested (0x1F7F)"
}
```
