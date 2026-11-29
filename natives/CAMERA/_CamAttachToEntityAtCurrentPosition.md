---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _CAM_ATTACH_TO_ENTITY_AT_CURRENT_POSITION

```c
// 0x1E4CF9F600CCF782
void _CAM_ATTACH_TO_ENTITY_AT_CURRENT_POSITION(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCD9D0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(cam, entity): 143ceadb0 resolves both (140a0f4b0, 140350170) and 142e89ae0 creates the 0x70-byte attach record at cam +0xd0 holding the entity and computes the local offset from the cam position (142e89b80 inverse transform); 0x9649 (cam, entity, offset) uses the same record with an explicit offset, so the suffixed form sorts first as _ATTACH_SCRIPT_AREA_TO_ENTITY_AT_CURRENT_POSITION does"
}
```
