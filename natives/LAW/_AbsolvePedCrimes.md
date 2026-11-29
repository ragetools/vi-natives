---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _ABSOLVE_PED_CRIMES

```c
// 0x86C2F731EA528E4D
void _ABSOLVE_PED_CRIMES(Entity p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C040E0",
 "calls": 140,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(ped, category, otherEntity or null): FUN_142af4ee0 -> FUN_142af0420 walks the ped's law record map (component via +0x9c, lock DAT_1492c73e8), keeps entries whose entity matches (null = any) and whose type's group field equals category (FUN_1402eb220), and frees them (FUN_142aedc70); scripts call (player,0,player) beside CLEAR_PLAYER_WANTED_LEVEL; 2nd entry of the sorted table, before A2BD, so the"
}
```
