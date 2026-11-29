---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_ENTITY_AUDIO_FLAG

```c
// 0x6AF65AE9540919BE
BOOL _ADD_ENTITY_AUDIO_FLAG(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF0930",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_ENTITY_AUDIO_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity,int,bool)->bool: FUN_144c107e0 resolves the entity (FUN_140350170), builds a type-8 record (FUN_1419770a0, FUN_142432790) and either updates the existing entity audio (FUN_141977810 true -> FUN_14246fd70) or creates one (FUN_14183b4c0 -> FUN_1456e4bc0); scripts pass (vehicle,2,0) after doors locked, right after 0xBF04; bracket _ADD_CONVERSATION_CALLBACK < x < 0xBF04 < ADD_E"
}
```
