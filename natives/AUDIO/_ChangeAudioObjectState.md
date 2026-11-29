---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CHANGE_AUDIO_OBJECT_STATE

```c
// 0xF5FA75CD1DB37E7D
BOOL _CHANGE_AUDIO_OBJECT_STATE(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF2760",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_CHANGE_AUDIO_OBJECT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash a, hash b, bool) -> bool: FUN_144c0e530 resolves a in audio metadata store 0 (DAT_14764e3a0[0]) and b as game object type 0x36 in store 2, maps b through the audio engine DAT_14ab5cdf8, then posts a message with the bool; one call (gamemodes.story000, 0x3802EB62, 1) when a mapped hash changes; meaning unknown, bracket CANCEL_MUSIC_EVENT < x < CLEAR_CONVERSATION_HISTORY"
}
```
