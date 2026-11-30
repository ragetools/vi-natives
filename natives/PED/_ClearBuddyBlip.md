---
ns: PED
aliases: ["_CLEAR_COMBAT_TARGET_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_BUDDY_BLIP

```c
// 0xAB23D30A68850FA4
void _CLEAR_BUDDY_BLIP(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7850",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped): buddy-state component +8 -> linked entity's component (blip modifier family), looks up hash 0x2C9C4E99 via GetBlipFromEntity and frees the object at +0x130 (BlipSetText cleanup); gangescape calls it when a stored id changes | blind second reading: _CLEAR_BUDDY_BLIP_TEXT"
}
```
