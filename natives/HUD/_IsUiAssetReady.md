---
ns: HUD
aliases: ["_IS_UI_VIDEO_PLAYING"]
confidence: rage.tools estimate low
---
## _IS_UI_ASSET_READY

```c
// 0x908357481A817D45
BOOL _IS_UI_ASSET_READY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC450",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_IS_UI_ASSET_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> bool: 1444d1630 looks the hash up in the UI asset manager from 1422d3380 (shared only with 0x1F7F request and 0xD4B7 release); true via special path 1455347f0 or when entry state +0x1c4 == 9. Scripts poll it after 0x1F7F, then push the hash into a UI field."
}
```
