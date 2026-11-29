---
ns: HUD
confidence: rage.tools estimate low
---
## _IS_UI_VIDEO_PLAYING

```c
// 0x908357481A817D45
BOOL _IS_UI_VIDEO_PLAYING(int p0);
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
 "estimate": "HUD::_IS_UI_VIDEO_PLAYING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (videoHash) -> bool: 1444d1630 -> 142262730 on manager DAT_147528458: finds the entry, special path 1422627b0/1455347f0, else state byte +0x1c4 == 9; scripts pass the hash of \"misc/misc_v_sg18521_video\" and wait for it after 0x1F7F"
}
```
