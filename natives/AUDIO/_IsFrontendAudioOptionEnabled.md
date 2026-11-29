---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_FRONTEND_AUDIO_OPTION_ENABLED

```c
// 0x89839F28C39A7645
BOOL _IS_FRONTEND_AUDIO_OPTION_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x04BF5830",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_FRONTEND_AUDIO_OPTION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: byte +0x52 of the object returned by vfunc +0x48 of DAT_14aad3ce0+8; shared.cs adds tag Global_1500 to a hash set when true; meaning unread; bracket 0x16F6 < x < IS_GAME_IN_CONTROL_OF_MUSIC"
}
```
