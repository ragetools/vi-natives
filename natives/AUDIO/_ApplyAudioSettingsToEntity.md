---
ns: AUDIO
confidence: rage.tools estimate low
---
## _APPLY_AUDIO_SETTINGS_TO_ENTITY

```c
// 0xFCBF9A1833FF0D29
BOOL _APPLY_AUDIO_SETTINGS_TO_ENTITY(Entity p0, Hash p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF1140",
 "calls": 11,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "AUDIO::_APPLY_AUDIO_SETTINGS_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144c0fed0 finds an audio object of type 0x121 by hash in the game object store, wraps it in the same type-8 entity audio record as 0x6AF6 and applies it locally (FUN_145abfcc0) or broadcasts (FUN_14246ff90); false when the object is missing"
}
```
