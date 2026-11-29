---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_AT_INDEX

```c
// 0x8C7E3B143C915291
BOOL _TRY_GET_LOCATION_AT_INDEX(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509890",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index, int* out) -> bool via FUN_14450eb10 -> FUN_142b31f80 (disassembly): store singleton DAT_149e25720 (FUN_1419f8490), walks its swiss-table groups (0x410 bytes, 16 entries of 0x40) to the index-th live entry and writes its key; scripts iterate it and pass each key to 0x1D3E; the same store serves 0xD23AE8BF4D6DF467 (sorted in GET_L..) and the GET_NUM_ counts 0x9385/0xE074/0x62"
}
```
