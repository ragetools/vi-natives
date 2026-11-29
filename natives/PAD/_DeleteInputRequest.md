---
ns: PAD
confidence: rage.tools estimate low
---
## _DELETE_INPUT_REQUEST

```c
// 0xB02B860C01D73770
BOOL _DELETE_INPUT_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BC9180",
 "calls": 1107,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PAD::_DELETE_INPUT_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (4-byte request handle from 0xFCF521ABE199E7EF) -> FUN_1406ccfe0 removes it from the layer's request stack DAT_14ab78818[slot*0x60] and returns whether removed; after _CREATE_PERSISTENT_CHARACTER and before DELETE_PED; noun guessed (the add natives' word should match)"
}
```
