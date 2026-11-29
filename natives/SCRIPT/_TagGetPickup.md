---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_PICKUP

```c
// 0xDBBC3614D6BAB0FA
Entity _TAG_GET_PICKUP(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044675B0",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "(tag) -> 2-cell entity: 145c49e60 -> 141e466b0 tag -> runtime id -> JMP 145cda650 = MOV R9D,0xBC9403C8 (joaat pickup); JMP 140c14570, the typed getter of _TAG_GET_PROP/_TAG_GET_WEAPON_PICKUP; callers PREVENT_COLLECTION_OF_PORTABLE_PICKUP; PERSCHAR_PED < PICKUP < PROP"
}
```
