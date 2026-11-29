---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_DOOR_FROM_HASH

```c
// 0xB8F41C8FCC445A9F
unsigned int _GET_DOOR_FROM_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1B00",
 "calls": 9823,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "bracket GET_CURRENT_TARGET_FOR_PED..GET_GAMEPLAY_CAM_COORD, prefix GET_; 0x143ce29d0 -> 0x143ce19d0: 0x14135f2e0 hash map 0x147c22890 -> handle, 0x1417ca600 object, returns obj+0x10 (1 cell); the result feeds IS_DOOR_CLOSED (148), 0xADC1 (392), 0xA1F2 (332); RDR GET_ENTITY_BY_DOORHASH takes 2 args and returns an entity, cells do not fit"
}
```
