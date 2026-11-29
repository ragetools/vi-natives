---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_PERSCHAR_DIRT_INTENSITY

```c
// 0x8F569CB89CA9B778
void _SET_PERSCHAR_DIRT_INTENSITY(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90E90",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar hash, float 0..1) -> void: 1427ca230 resolves the perschar ped and stores the float at +0xa4 of its component 144e586e0, then refreshes it (1450b6bd0); 0xD3772573BB676DDD returns that value (default 1.0); a script timer lowers it by 0.01 every 100 ms and calls _RESET_PERSCHAR_DIRT when it reaches 0, other sites set 0; intensity is a reading of that fade"
}
```
