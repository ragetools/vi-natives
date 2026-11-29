---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_AUDIO_GROUP_SLOT_ACTIVE

```c
// 0x58F42912BE725C5A
BOOL _IS_AUDIO_GROUP_SLOT_ACTIVE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5770",
 "calls": 144,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_AUDIO_GROUP_SLOT_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (groupHandle from 9E92, section<4) -> bool: 141a0d960 resolves the group, returns byte +0x27e of section[idx] (array +0x1e0, stride 0x290); it is the 9E92 group's twin of 5CA5 (+0x27c), not an audio object; bracket IS_ANY_SPEECH_PLAYING..IS_GAME_IN_CONTROL_OF_MUSIC excludes IS_AI_, so the group noun must sort between ANY_SPEECH and GAME; unsettled"
}
```
