---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_PLAYER_FOCUS_ENTITY_DISTANCES

```c
// 0xC52CF6E8C7F5D1CA
void _SET_PLAYER_FOCUS_ENTITY_DISTANCES(Entity p0, float p1, float p2);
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
 "estimate": "AUDIO::_SET_PLAYER_FOCUS_ENTITY_DISTANCES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, float, float): for vehicle/ped/object entities (type 2..4) -> 144865260: local player component (144da6540) +0x1070 -> 1440f2160(entity, f1, f2) and adds the entity to a list at +0xf8; scripts pass 15.0/14.5 or 0/0 after SET_PED_AS_GROUP_MEMBER; sorts SET_PLAYER_ANGRY < x < SET_PORTAL_SETTINGS_OVERRIDE"
}
```
