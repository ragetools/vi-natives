---
ns: HUD
confidence: rage.tools estimate low
---
## _REQUEST_UI_VIDEO

```c
// 0x1F7F71FFDCAB856A
BOOL _REQUEST_UI_VIDEO(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC620",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_REQUEST_UI_VIDEO",
 "estimate_confidence": "low",
 "estimate_evidence": "bracket,confidence:low: (videoHash) -> bool: 1444d1550 -> 142262120(DAT_147528458, hash, 0) creates the entry (0x40 bytes, 142261740) when missing and returns its readiness; scripts poll it until true, then poll 0x9083, and release with 0xD4B7; not the EVENTS_UI manager (DAT_149e249a8), so the EVENTS_UI_ bracket is not followed"
}
```
