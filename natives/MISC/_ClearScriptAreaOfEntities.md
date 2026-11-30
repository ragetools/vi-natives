---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_SCRIPT_AREA_OF_ENTITIES

```c
// 0xF9E01EE54ADFE622
void _CLEAR_SCRIPT_AREA_OF_ENTITIES(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C18B60",
 "calls": 348,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "area id (144f1f810) + 64-bit flags -> 141be7250 (flag masks 1461613e0/146161420); scripts pass exactly the flag values they pass to _CLEAR_VOLUME_AREA (0xB5C0583, 0x1B5C4583, 8, 520, 0x40000, 0x1040008), next to FREEZE_ENTITY_POSITION"
}
```
