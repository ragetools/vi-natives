---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_MODE_LOW

```c
// 0x760409C0C75079C0
BOOL _IS_PROTAGONIST_MODE_LOW();
```

## Return value

## Research
```json
{
 "rva": "0x04503700",
 "calls": 24,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_LOW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_145f18460 = manager +0x194 == 0; scripts set \"bad\"/\"Low\" dialogue values when it is true and \"good\"/\"High\" otherwise; between 0x7FDE (+0x191) and 0x0250 (==3)"
}
```
