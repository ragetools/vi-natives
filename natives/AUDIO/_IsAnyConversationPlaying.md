---
ns: AUDIO
confidence: rage.tools estimate medium
---
## _IS_ANY_CONVERSATION_PLAYING

```c
// 0x0FE6A1905D353621
BOOL _IS_ANY_CONVERSATION_PLAYING(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF5520",
 "calls": 2574,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_ANY_CONVERSATION_PLAYING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among GET_VEHICLE_PED_IS_USING < IS_AMBIENT_SPEECH_PLAYING < IS_ANY_POSITIONAL_SPEECH_PLAYING < IS_ANY_SCRIPTED_CONVERSATION_ONGOING < IS_ANY_CONVERSATION_PLAYING < IS_ANY_SPEECH_PLAYING < AUDIO_IS_MUSIC_PLAYING < IS_GAME_IN_CONTROL_OF_MUSIC < IS_MISSION_NEWS_STORY_UNLOCKED; "
}
```
