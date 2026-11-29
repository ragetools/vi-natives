---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_GAME_CONFIG_ID

```c
// 0x90AF79FF69428A0E
void _GET_CURRENT_GAME_CONFIG_ID(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C091A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_GET_CURRENT_GAME_CONFIG_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&out) -> 143c31410 writes the dword at *(DAT_14aae3b70)+0xd0 (FUN_1401b3bf0), a singleton read by 133 functions; one shared caller uses it as a key with 0xBE40DF04; meaning unknown, placeholder sorting before _GET_CURRENT_GAME_MODE_HASH"
}
```
