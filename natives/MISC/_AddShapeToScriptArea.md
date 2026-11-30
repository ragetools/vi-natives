---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _ADD_SHAPE_TO_SCRIPT_AREA

```c
// 0x8D0258883745CB4F
BOOL _ADD_SHAPE_TO_SCRIPT_AREA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C187F0",
 "calls": 76,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(script area id, shape object) -> bool: FUN_1413975d0 finds the area, its shape (+0x18) must be type 0x5B7E886D (composite), FUN_143c1c5d0 builds a shape from the script object by its type hash (a box filled from GET_VOLUME_COORDS/ROTATION/SCALE*0.5) and appends it to the composite list; address run _ADD_MAP_STATE_REQUEST.._ATTACH_SCRIPT_AREA_TO_ENTITY"
}
```
