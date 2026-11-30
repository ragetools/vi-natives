---
ns: MISC
aliases: ["_FORCE_APPLY_OUTFIT_COLLECTION_TO_PED"]
confidence: rage.tools exe-ghidra-consensus
---
## _FORCE_APPLY_OUTFIT_FROM_COLLECTION_TO_PED

```c
// 0x445E49C55E96BD9E
BOOL _FORCE_APPLY_OUTFIT_FROM_COLLECTION_TO_PED(int collection, Any outfit, Ped p2, int flags);
```

## Parameters
* **collection**:
* **outfit**:
* **p2**:
* **flags**:

## Return value

## Research
```json
{
 "rva": "0x03E84630",
 "calls": 13,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Resolves ped, calls outfit-apply core (collection, ped, &outfit, 0, 0, flags; bit 0x80 by flags) walking outfit/kit tables. Scripts pass an outfit struct built from a per-character hash and PLAYER_PED_ID, flags 0 or 142. | blind second reading: _FORCE_APPLY_OUTFIT_COLLECTION_TO_PED"
}
```
