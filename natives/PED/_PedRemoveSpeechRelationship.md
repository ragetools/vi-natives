---
ns: PED
confidence: rage.tools estimate medium
---
## _PED_REMOVE_SPEECH_RELATIONSHIP

```c
// 0x21F60CB9D4B31E8F
void _PED_REMOVE_SPEECH_RELATIONSHIP(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD32E0",
 "calls": 335,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PED_REMOVE_SPEECH_RELATIONSHIP",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among PED_CLEAR_LOCO_MOTION < COMPUTE_PED_MOVE_BLEND_RATIO_FOR_MAX_SPEED < PED_SET_INTERACTED_WITH_PLAYER < PED_SET_SIMPLE_PLAYER_MEMORY < PED_REMOVE_SPEECH_RELATIONSHIP < PED_WAS_KILLED_BY_HEADSHOT < PLAY_FACIAL_ANIM < QUERY_PERSCHAR_INDEX_FROM_HASH < REFRESH_CARRIED_PED_FOR_PED; "
}
```
