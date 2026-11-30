---
ns: MISC
confidence: rage.tools estimate low
---
## _DOES_TYPED_ASSET_EXIST

```c
// 0xD1ACB47F05307118
BOOL _DOES_TYPED_ASSET_EXIST(Any* p0);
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
 "estimate": "MISC::_DOES_TYPED_ASSET_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "64-bit key looked up in sorted asset key tables (binary search over 0x14929d720 lists); returns found; scripts iterate an enum's values and keep those for which it is true"
}
```
