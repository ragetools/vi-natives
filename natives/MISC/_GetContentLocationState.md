---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CONTENT_LOCATION_STATE

```c
// 0xAD99F2BEBF0B1BA8
BOOL _GET_CONTENT_LOCATION_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1190",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_CONTENT_LOCATION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash) -> state: thunk_FUN_142f6d2d0 looks up DAT_149e25070 and returns byte +0x14 if set, else 1 or 5 from child +0x34 and flag bits 10/7 of +0x10; scripts compare with 1 and feed it with the same location to 0x6C86541175C8A400/0xBA435D08165B8026; CONTENT_LOCATION follows the earlier waves' low vocabulary, prefix GET_C"
}
```
