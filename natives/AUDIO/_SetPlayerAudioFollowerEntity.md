---
ns: AUDIO
aliases: ["_SET_PLAYER_FOCUS_ENTITY_DISTANCES"]
confidence: rage.tools estimate low
---
## _SET_PLAYER_AUDIO_FOLLOWER_ENTITY

```c
// 0xC52CF6E8C7F5D1CA
void _SET_PLAYER_AUDIO_FOLLOWER_ENTITY(Entity p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF9130",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_PLAYER_AUDIO_FOLLOWER_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "for vehicle/ped/object entities: local player component +0x1070 -> 1440f2160(entity, f1, f2) and the audio manager's +0x100 entity slot is set to it; scripts pass a new group member ped with 15.0, 14.5"
}
```
