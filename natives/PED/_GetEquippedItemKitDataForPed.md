---
ns: PED
aliases: ["_GET_EQUIPPED_KITS_FOR_PED"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_EQUIPPED_ITEM_KIT_DATA_FOR_PED

```c
// 0x21657BA953693A3B
Any _GET_EQUIPPED_ITEM_KIT_DATA_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E85540",
 "calls": 84,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves ped, reads its appearance component (+0x9c) list at +0x160 and returns an ItemKitData[] (class 0x6DDABCF4A2420781); 85 call sites foreach it for PLAYER_PED_ID; beside _GET_EQUIPPED_OUTFIT_FOR_PED. | adjudicated (B)"
}
```
