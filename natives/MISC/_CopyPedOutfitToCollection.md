---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _COPY_PED_OUTFIT_TO_COLLECTION

```c
// 0xB50C7619AE6B8700
BOOL _COPY_PED_OUTFIT_TO_COLLECTION(Ped p0, int outfitCollection);
```

## Parameters
* **p0**:
* **outfitCollection**:

## Return value

## Research
```json
{
 "rva": "0x03E83710",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "same wrapper as 0x01905CE10F8F2159 but copies every appearance layer and worn item; scripts copy a tagged ped's look into a fresh collection or a perschar outfit handle, then strip tag items (HIGH_HEELS) | blind second reading: _COPY_PED_INVENTORY_ITEMS_TO_OUTFIT_COLLECTION"
}
```
