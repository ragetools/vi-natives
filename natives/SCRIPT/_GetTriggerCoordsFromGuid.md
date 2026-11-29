---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_TRIGGER_COORDS_FROM_GUID

```c
// 0x80FEFC7717285E68
Vector3 _GET_TRIGGER_COORDS_FROM_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85FC0",
 "calls": 36,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "SCRIPT::_GET_TRIGGER_COORDS_FROM_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 16-byte GUID -> GUID map DAT_14a922c08/c10, returns record +0x30 (12 bytes) as a Vector3; callers pass _GET_SCRIPT_THREAD_GUID(this thread) and use it as the script's anchor point (LOAD_SCENE_START_SPHERE, distance checks, SET_MINIMAP_FOW_REVEAL_COORDINATE); bracket GET_TRAIN_CARRIAGE..GET_VEHICLE_ATTACHED_TO_CARGOBOB"
}
```
