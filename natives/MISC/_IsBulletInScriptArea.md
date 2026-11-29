---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _IS_BULLET_IN_SCRIPT_AREA

```c
// 0x765C023CFD68C8C9
BOOL _IS_BULLET_IN_SCRIPT_AREA(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8BBF0",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(scriptAreaId, BOOL byLocalPlayer) -> bool: 144f1f810(id) script area, optional local player ped, 14253cfa0 walks the bullet table 0x1495871d8 (count 0x1495874f8) with 14253cb80; IS_BULLET_IN_AREA (0x3e8bb80, the handler just before) walks the same table via 14253d000"
}
```
