---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_WEATHER_TYPE_FROZEN

```c
// 0x9E97248D209BAC99
BOOL _IS_WEATHER_TYPE_FROZEN();
```

## Return value

## Research
```json
{
 "rva": "0x03E8C8E0",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_WEATHER_TYPE_FROZEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> DAT_14ab461b0 != -1; script reads it right after _SET_WEATHER_TYPE_FROZEN; sorts after IS_PLAYER_WANTED_LEVEL_GREATER"
}
```
