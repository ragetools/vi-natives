---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_DATA_HASH_FOR_THIS_SCRIPT

```c
// 0x3018DD44F15019DC
void _SET_DATA_HASH_FOR_THIS_SCRIPT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C12C20",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_DATA_HASH_FOR_THIS_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): FUN_142a1df20 inserts (hash, current script thread id from TLS+0x1478 +0x348) into map DAT_147bc5d20; shared/story000 register four to eight constant hashes at story start (0xDA913C5D, 0x95D37E3D...), none resolved; purpose of the map unknown"
}
```
