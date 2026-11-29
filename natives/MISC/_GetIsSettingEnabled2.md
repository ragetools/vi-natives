---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_SETTING_ENABLED_2

```c
// 0xBFCFFA7EB291CB6F
BOOL _GET_IS_SETTING_ENABLED_2();
```

## Return value

## Research
```json
{
 "rva": "0x044BEA50",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_SETTING_ENABLED_2",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6020: user settings byte +0x37b (not gated by +0x37c); gamemodes picks a 15000 ms timer when true and 3000 ms otherwise (an extended-time option, guessed); second of the run"
}
```
