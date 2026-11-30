---
ns: HUD
aliases: ["_RELEASE_UI_VIDEO"]
confidence: rage.tools estimate low
---
## _UI_ASSET_RELEASE

```c
// 0xD4B70328274D099E
void _UI_ASSET_RELEASE(int p0);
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
 "estimate": "HUD::_UI_ASSET_RELEASE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> 1444d0ef0 on the UI asset manager 1422d3380: finds the entry and releases it for the calling thread (142262a00, 141010e60); scripts call it in cleanup when the asset was requested with 0x1F7F."
}
```
