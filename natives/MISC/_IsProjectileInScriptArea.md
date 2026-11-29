---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _IS_PROJECTILE_IN_SCRIPT_AREA

```c
// 0x2CCF466CEB1A1080
BOOL _IS_PROJECTILE_IN_SCRIPT_AREA(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8C3D0",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(scriptAreaId, BOOL byLocalPlayer) -> bool: 144f1f810(id) script area, optional local player, 142568c30 walks the projectile manager 0x1499aaf70; sits between IS_PROJECTILE_IN_AREA and IS_PROJECTILE_TYPE_IN_AREA, the script-area twin like 0x765C/0x7A04"
}
```
