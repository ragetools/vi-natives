---
ns: UIEVENTS
aliases: ["_REQUEST_UI_VIDEO"]
confidence: rage.tools estimate low
---
## _EVENTS_UI_LOAD_ASSET

```c
// 0x1F7F71FFDCAB856A
BOOL _EVENTS_UI_LOAD_ASSET(int p0);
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
 "estimate": "UIEVENTS::_EVENTS_UI_LOAD_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> bool: 1444d1550 on the UI asset manager (1422d3380, sibling of the EVENTS_UI getter 1422d3360) creates the hash entry when missing and returns whether it is loaded; scripts poll it until true, then 0x9083, release with 0xD4B7. Sort window forces EVENTS_UI_."
}
```
