---
ns: AUDIO
confidence: rage.tools estimate low
---
## _UNDO_ENTITY_AUDIO_SETTINGS

```c
// 0xE762788D92177600
BOOL _UNDO_ENTITY_AUDIO_SETTINGS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BFA550",
 "calls": 172,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_UNDO_ENTITY_AUDIO_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool owner) -> bool: 144bfb230 applies an empty category-8 settings block (0x200000002) through the same 1414e4fc0 as 334F, resetting what 334F applied; scripts call it on a vehicle before 334F sets a radio-genre block; bracket TRIGGER_MUSIC_EVENT_WITH_HASH..UNLOCK_MISSION_NEWS_STORY; verb unsettled"
}
```
