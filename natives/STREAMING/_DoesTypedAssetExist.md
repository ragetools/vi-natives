---
ns: STREAMING
confidence: rage.tools estimate low
---
## _DOES_TYPED_ASSET_EXIST

```c
// 0xD1ACB47F05307118
BOOL _DOES_TYPED_ASSET_EXIST(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BDCA0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STREAMING::_DOES_TYPED_ASSET_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f7000(i64): FUN_144f66960(key) != 0, a 64-bit-key resource lookup also used by LOD/drawable code (FUN_141078120, FUN_140037790 add-ref and +6 index); scripts filter arrays of 64-bit enum values through it; noun a guess, must sort after DOES_TEXT_LABEL_EXIST"
}
```
