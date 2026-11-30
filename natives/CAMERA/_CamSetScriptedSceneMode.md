---
ns: CAMERA
aliases: ["_CAM_SET_GAMEPLAY_DIRECTOR_FLAG"]
confidence: rage.tools estimate low
---
## _CAM_SET_SCRIPTED_SCENE_MODE

```c
// 0xB1C4929E3F0CECF8
void _CAM_SET_SCRIPTED_SCENE_MODE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCDC90",
 "calls": 161,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_CAM_SET_SCRIPTED_SCENE_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "145dad9c0 stores the bool at byte +0xa93 of the gameplay camera director (0x1499fece8). Scripts set 1 at a scene start beside SET_PED_CONFIG_FLAG 526 and player control, 0 at the end with interactive-focus clears."
}
```
