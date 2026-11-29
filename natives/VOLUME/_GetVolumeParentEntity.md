---
ns: VOLUME
confidence: rage.tools estimate low
---
## _GET_VOLUME_PARENT_ENTITY

```c
// 0xF3A2846480287202
Entity _GET_VOLUME_PARENT_ENTITY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A877B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "VOLUME::_GET_VOLUME_PARENT_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume id) -> entity: 140e49db0 volume, 14266e0d0 component of type DAT_147bba034 holding an entity reference (+8/+0x10), handle via 1402a6520; the script falls back to GET_VOLUME_COORDS offsets when null; LOCK_REQUEST_STATUS < it < ROTATION"
}
```
