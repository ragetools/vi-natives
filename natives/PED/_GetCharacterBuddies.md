---
ns: PED
aliases: ["_GET_BUDDIES_OF_PED"]
confidence: rage.tools estimate low
---
## _GET_CHARACTER_BUDDIES

```c
// 0xABF64623D443A26C
int _GET_CHARACTER_BUDDIES(Ped p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCA760",
 "calls": 78,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_CHARACTER_BUDDIES",
 "estimate_confidence": "low",
 "estimate_evidence": "ped component FUN_145226dc0 list at +0x680: appends each other entity of type 3 except the ped itself to the array, returns count; scripts call with PLAYER_PED_ID and foreach the handles"
}
```
