---
ns: OBJECT
confidence: rage.tools estimate low
---
## _PLAY_SCRIPTED_MAP_ANIMATION

```c
// 0xA5016779EEC949E3
void _PLAY_SCRIPTED_MAP_ANIMATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0FCD0",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_PLAY_SCRIPTED_MAP_ANIMATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> 140dc57f0(&obj, id) then 141743c70(obj); the id comes from 0x41A3(content hash \"design_content_exclusive/csc_mlm_wrhs_bnk2_blcny\", ...), alternates with 0xC8E7 on the same ids, later released by 0x1F33; must sort between _PLAY_POSTFX and _PRELOAD_POSTFX"
}
```
