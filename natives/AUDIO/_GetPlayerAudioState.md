---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_PLAYER_AUDIO_STATE

```c
// 0x16DB948F087643BE
int _GET_PLAYER_AUDIO_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04BF47C0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_PLAYER_AUDIO_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: returns DAT_14aac1a90, written by setter FUN_1426dfa60; script maps 0..4 to five sound hashes for one soundbank; state source unread; must sort above _GET_PED_PAIRED_ENTITY and below GET_PLAYER_RADIO_STATION_GENRE"
}
```
