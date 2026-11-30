---
ns: ENTITY
aliases: ["_IS_ENTITY_AUDIO_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_ENTITY_DESTROYED

```c
// 0xB2170824FAB89C21
BOOL _IS_ENTITY_DESTROYED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4340",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_IS_ENTITY_DESTROYED",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle: damage component +0x70 >= 1.0; object: health +0x3BC == 0 or health ratio below a fragment threshold / broken flag; called on a tagged prop before resetting its audio; sorts IsAmbientSpeechDisabled..IsPedPainAudioDisabled"
}
```
