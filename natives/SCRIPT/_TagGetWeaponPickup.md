---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_WEAPON_PICKUP

```c
// 0x478CCB452B238A2B
Entity _TAG_GET_WEAPON_PICKUP(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467D00",
 "calls": 387,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "141cebc10 -> 141cebdb0 -> 141fbcc40: MOV R9D,0x4bd3e199; JMP 140c14570, the typed getter shared with _TAG_GET_PROP etc.; 0x4BD3E199 = joaat(\"weaponpickup\"), a record type of the registry; follows _TAG_GET_VOLUME with 0x71F899B60AD82152 (tag, scope, &out) between them as its _DATA getter; results go to PREVENT_COLLECTION_OF_PORTABLE_PICKUP and _SET_CARRIABLE_PICKUP_LIGHT"
}
```
