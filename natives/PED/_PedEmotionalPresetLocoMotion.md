---
ns: PED
confidence: rage.tools estimate medium
---
## _PED_EMOTIONAL_PRESET_LOCO_MOTION

```c
// 0xB74A8687554FAF25
void _PED_EMOTIONAL_PRESET_LOCO_MOTION(Entity p0, int p1, Entity p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04BD2F40",
 "calls": 585,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "PED::_PED_EMOTIONAL_PRESET_LOCO_MOTION",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among NAVMESH_ACTIVATE_SWAP < NAVMESH_DEACTIVATE_SWAP < NAVMESH_IS_SWAP_ACTIVE < PED_APPLY_SPEECH_RELATIONSHIP < PED_EMOTIONAL_PRESET_LOCO_MOTION < PED_CLEAR_LOCO_MOTION < COMPUTE_PED_MOVE_BLEND_RATIO_FOR_MAX_SPEED < PED_SET_INTERACTED_WITH_PLAYER < PED_SET_SIMPLE_PLAYER_MEMORY; "
}
```
