---
ns: MISC
aliases: ["STAT_IS_PLAYER_VEHICLE_ABOVE_OCEAN"]
confidence: rage.tools estimate low
---
## _IS_PENDING_DEEPLINK

```c
// 0xA9D50FC8EDC2D109
BOOL _IS_PENDING_DEEPLINK();
```

## Return value

## Research
```json
{
 "rva": "0x03CD4810",
 "calls": 8,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_PENDING_DEEPLINK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: singleton DAT_147bb4f18 [0] != 0; always followed by 0x98CB(true), which frees that object; DEEPLINK is a guess (see 0x2CA5)",
 "scripthook_vi_guess": "STAT_IS_PLAYER_VEHICLE_ABOVE_OCEAN",
 "scripthook_vi_confidence": "inferred-medium"
}
```
