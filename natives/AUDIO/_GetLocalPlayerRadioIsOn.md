---
ns: AUDIO
aliases: ["_GET_LOCAL_PLAYER_AUDIO_FLAG"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_RADIO_IS_ON

```c
// 0x5B3F2FC4B516FABC
BOOL _GET_LOCAL_PLAYER_RADIO_IS_ON();
```

## Return value

## Research
```json
{
 "rva": "0x04BF4590",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_LOCAL_PLAYER_RADIO_IS_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "Audio engine DAT_14ab5cdf8 -> local player audio entity (144fd45b0) byte +0x3D7, the same radio-on flag 2D6C reads per entity; sorts _GET_LISTENER_PED_IN_SCRIPTED_CONVERSATION..GET_MUSIC_PLAYTIME"
}
```
