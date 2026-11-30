---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _ADD_ENTITY_AUDIO_FLAG

```c
// 0x6AF65AE9540919BE
BOOL _ADD_ENTITY_AUDIO_FLAG(Entity p0, int flag, BOOL toggle);
```

## Parameters
* **p0**:
* **flag**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x04BF0930",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_144c107e0 resolves the entity, builds a type-8 entity audio record (shared with UNLOCK_MISSION_NEWS_STORY/FREEZE_MICROPHONE helpers) and applies it locally (FUN_1456e4bc0) or broadcasts (FUN_14246fd70); true on success; scripts call (vehicle,2,0) next to 0xBF04 | blind second reading: _ADD_ENTITY_AUDIO_EMITTER"
}
```
