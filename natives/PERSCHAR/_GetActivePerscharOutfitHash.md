---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_ACTIVE_PERSCHAR_OUTFIT_HASH

```c
// 0x191BF9A5317725A0
int _GET_ACTIVE_PERSCHAR_OUTFIT_HASH(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E848E0",
 "calls": 255,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(perschar hash, bool) -> uint: binary search of the perschar table DAT_1478aba10 (stride 0x948) returning field [8+bool] (+0x20 / +0x24); the value is the key 0x0E21 maps to an outfit collection (its items carry category joaat(\"hats\") 0x9925C067, FUN_141aaa820); scripts compare (p,0) with (p,1) and set the outfit to (p,1) when they differ, so 0 = current; between FORCE_ROOM_FOR_ENTITY and GET_ANGL"
}
```
