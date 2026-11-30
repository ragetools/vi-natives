---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SCRIPT_AREA_SPAWN_POINT

```c
// 0xF4500707E601A433
BOOL _GET_SCRIPT_AREA_SPAWN_POINT(int area, int index, Ped p2, Any* outPoint);
```

## Parameters
* **area**:
* **index**:
* **p2**:
* **outPoint**:

## Return value

## Research
```json
{
 "rva": "0x03C19AB0",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "141912670: area extension 0x93, index < count (+0x10), copies entry (stride 0xE0: id, flags, vec, float) to out; scripts loop i < 0x0915(area) with PLAYER_PED_ID and match out.f_0 against an id. 'spawn point' noun is a guess. | third blind reading agrees: _GET_SCRIPT_AREA_SPAWN_POINT"
}
```
