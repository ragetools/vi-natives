---
ns: MISC
aliases: ["_IS_PED_PERSCHAR_OF_TYPE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _COPY_APPEARANCE_OF_PED_TO_OUTFIT_COLLECTION

```c
// 0xC4A66B60B1AB2291
BOOL _COPY_APPEARANCE_OF_PED_TO_OUTFIT_COLLECTION(Ped p0, int outfitCollection);
```

## Parameters
* **p0**:
* **outfitCollection**:

## Return value

## Research
```json
{
 "rva": "0x03E835F0",
 "calls": 50,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "same outfit-copy body as 0x01905CE10F8F2159/0xB50C7619AE6B8700 (validates collection 0x141aab2b0, walks ped appearance layers +0x160/+0x168 and worn items into it) but adds only layers passing the per-layer check; scripts pass _REQUEST_OUTFIT_COLLECTION() | third blind reading agrees: _COPY_OUTFIT_COLLECTION_FROM_PED"
}
```
