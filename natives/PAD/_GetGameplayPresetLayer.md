---
ns: PAD
confidence: rage.tools estimate low
---
## _GET_GAMEPLAY_PRESET_LAYER

```c
// 0xBB1B5FAE4489DB07
int _GET_GAMEPLAY_PRESET_LAYER(Hash p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCADB0",
 "calls": 107,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PAD::_GET_GAMEPLAY_PRESET_LAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "under lock, FUN_1441caa40 looks the hash up in registry DAT_14ab77b90 and returns its 2-byte (id,slot) handle; scripts pass 'GameMode' etc. and feed the result to 0xFCF521ABE199E7EF(hash, 2, layer)"
}
```
