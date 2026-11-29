---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_AUDIO_FLAG

```c
// 0x5B3F2FC4B516FABC
BOOL _GET_LOCAL_PLAYER_AUDIO_FLAG();
```

## Return value

## Research
```json
{
 "rva": "0x04BF4590",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_LOCAL_PLAYER_AUDIO_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: audio engine DAT_14ab5cdf8 +0xFA0/+0xFA8 -> local player audio entity (FUN_144fd45b0) byte +0x3D7; the flag's meaning is unread; bracket 9170 < x < GET_MUSIC_PLAYTIME"
}
```
