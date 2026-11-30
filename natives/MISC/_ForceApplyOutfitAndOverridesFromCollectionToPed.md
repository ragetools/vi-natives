---
ns: MISC
aliases: ["_FORCE_APPLY_OUTFIT_COLLECTION_TO_PED_WITH_OVERRIDES"]
confidence: rage.tools exe-ghidra-consensus
---
## _FORCE_APPLY_OUTFIT_AND_OVERRIDES_FROM_COLLECTION_TO_PED

```c
// 0xE8D8030504D180D3
BOOL _FORCE_APPLY_OUTFIT_AND_OVERRIDES_FROM_COLLECTION_TO_PED(int collection, Any outfit, Ped p2, Any override1, Any override2, int flags);
```

## Parameters
* **collection**:
* **outfit**:
* **p2**:
* **override1**:
* **override2**:
* **flags**:

## Return value

## Research
```json
{
 "rva": "0x03E845B0",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "Resolves ped, then the same large outfit-apply core as 445E (collection, ped, &outfit, &p4, &p5, flags) with two extra hash pairs; shared.cs picks between this and 445E. Must sort before 445E. | blind second reading: _FORCE_APPLY_OUTFIT_COLLECTION_TO_PED_WITH_ITEMS"
}
```
