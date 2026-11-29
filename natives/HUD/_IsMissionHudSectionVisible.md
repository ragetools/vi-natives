---
ns: HUD
confidence: rage.tools estimate low
---
## _IS_MISSION_HUD_SECTION_VISIBLE

```c
// 0x606094A750936A9A
BOOL _IS_MISSION_HUD_SECTION_VISIBLE();
```

## Return value

## Research
```json
{
 "rva": "0x044CC400",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "HUD::_IS_MISSION_HUD_SECTION_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: 1444d1650 reads mission HUD DAT_149e24de0 byte +0x192 (model +0x18a, binding +0x38, set by setter 142396340); three update loops test it for 0; field meaning guessed"
}
```
