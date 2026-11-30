---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _COPY_PED_BASE_OUTFIT_TO_COLLECTION

```c
// 0x01905CE10F8F2159
BOOL _COPY_PED_BASE_OUTFIT_TO_COLLECTION(Ped p0, int outfitCollection);
```

## Parameters
* **p0**:
* **outfitCollection**:

## Return value

## Research
```json
{
 "rva": "0x03E836B0",
 "calls": 39,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "copies the ped's appearance layers that fail the per-layer check and lack tag 0x16962b54, plus worn items, into an outfit collection; scripts: c=_REQUEST_OUTFIT_COLLECTION(); this(player,c); _COPY_OUTFIT_COLLECTION_TO_PERSCHAR_OUTFIT(jason,c,...) | blind second reading: _COPY_PED_APPEARANCE_TO_OUTFIT_COLLECTION"
}
```
