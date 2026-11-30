---
ns: CAMERA
confidence: rage.tools exe-ghidra-medium
---
## _CAM_SET_GAMEPLAY_HEADING_AND_PITCH

```c
// 0xE18B647351886512
void _CAM_SET_GAMEPLAY_HEADING_AND_PITCH(float heading, float pitch, float blend, BOOL noSnap);
```

## Parameters
* **heading**:
* **pitch**:
* **blend**:
* **noSnap**:

## Research
```json
{
 "rva": "0x03CCDB70",
 "calls": 53,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "14422ccb0 sets two gameplay-camera angles (14422cd30, 14422cdb0, shared with _CAM_SET_GAMEPLAY_WORLD_HEADING); unless the bool is set it updates the director. Scripts pass GET_ENTITY_HEADING(vehicle)+offset and a pitch.",
 "estimate": "CAMERA::_CAM_SET_GAMEPLAY_HEADING_AND_PITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143ceabf0 -> 14422ccb0(x, y, z, 0, bool): 14422cd30 and 14422cdb0 set two gameplay-camera values through 145200680 / 141b43e50, the bool skips 140d54460; scripts pass GET_ENTITY_HEADING(+1.13) or a vehicle heading as x, a small pitch-like y (-0.29), z 0..1; sibling of 0x9DE5"
}
```
