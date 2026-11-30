---
ns: AUDIO
aliases: ["_CLEAR_CURRENT_SPEECH_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _CLEAR_CURRENT_AUDIO_SETTINGS_FOR_ENTITY

```c
// 0xBEFA10375C914966
BOOL _CLEAR_CURRENT_AUDIO_SETTINGS_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF2990",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_CLEAR_CURRENT_AUDIO_SETTINGS_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the entity's audio entity (emitter or by type) and posts a context-8 clear to its speech items; returns true when an audio entity was found; called on a vehicle after setup."
}
```
