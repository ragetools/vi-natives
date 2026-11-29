---
ns: OBJECT
confidence: rage.tools estimate low
---
## _START_DOOR_SWING_FROM_COORD

```c
// 0x5372511E1F717AFE
void _START_DOOR_SWING_FROM_COORD(Any p0, float p1, BOOL p2, Vector3 p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD90E0",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "OBJECT::_START_DOOR_SWING_FROM_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit door id, float, bool, vector): FUN_142c13020 resolves the door (FUN_140686700, record +0x2c entity) to a component, FUN_143ae7ff0 converts the coord into the door frame (FUN_14121af30) and applies the float with mode 6; scripts pass _0xB8F41C8FCC445A9F(hash) door ids, 20.0 and a world position; verb guessed (START_ sorts inside); bracket SHAKE_GAMEPLAY_CAM..STOP_CAM_POINTIN"
}
```
