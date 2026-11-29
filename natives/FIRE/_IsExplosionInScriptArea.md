---
ns: FIRE
confidence: rage.tools exe-behaviour
---
## _IS_EXPLOSION_IN_SCRIPT_AREA

```c
// 0x49C2A82A199DB28E
BOOL _IS_EXPLOSION_IN_SCRIPT_AREA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0E970",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(explosionType, scriptArea) -> 144f1f810(area id) resolves the script area, then 142549b80(type, area); literals 36 and -1 as type; ordered prefix IS_EXPLOSION_IN_ between _AREA and _SPHERE, vocabulary of _IS_EXPLOSION_IN_VOLUME and _IS_ENTITY_INSIDE_SCRIPT_AREA"
}
```
