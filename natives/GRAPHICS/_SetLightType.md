---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_LIGHT_TYPE

```c
// 0x878AF648126F5AA0
void _SET_LIGHT_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506B90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(light,int) -> FUN_144512300: entry byte +0x43, dirty +0x81; gamemodes switches on the value 1/2/3 and sets the type parameters afterwards (cone angles pi/6,pi/3 for 1; 0x96E1/0xF016 for 2 and 3)"
}
```
