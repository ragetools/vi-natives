---
ns: CAMERA
confidence: rage.tools exe-ghidra-medium
---
## _CAM_ATTACH_TO_ENTITY_OFFSET

```c
// 0x9649072BAF011119
void _CAM_ATTACH_TO_ENTITY_OFFSET(Cam cam, Entity p1, Vector3 offset);
```

## Parameters
* **cam**:
* **p1**:
* **offset**:

## Research
```json
{
 "rva": "0x03CCDA30",
 "calls": 16,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "143cead50 resolves the entity and the camera (DOES_CAM_EXIST getter), allocates a 0x70 attach transform at cam +0xd0 and stores the offset; sits after _CAM_ATTACH_TO_ENTITY_AT_CURRENT_POSITION.",
 "estimate": "CAMERA::_CAM_ATTACH_TO_ENTITY_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143cead50(id, entity, Vector3): object from map 0x149e40c58 (lock 0x149e40d98, flag +0x1e0 bit 2); 142e89be0 allocates a 0x70 transform at +0xd0, stores the offset at +0x50 and computes the position from the entity matrix (142e878a0); id is f_10 of a struct filled by 0xAAAF (after CREATE_CAMERA_WITH_PARAMS); scripts pass PLAYER_PED_ID and Global_E0; that the pool holds cameras is n"
}
```
