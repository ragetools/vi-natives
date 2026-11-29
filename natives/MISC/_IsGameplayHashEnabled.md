---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_GAMEPLAY_HASH_ENABLED

```c
// 0x81CFD7C096D67A69
BOOL _IS_GAMEPLAY_HASH_ENABLED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0EC10",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_GAMEPLAY_HASH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: 141d57530 tests membership in the hash set at DAT_14aae3b70+0x30/+0x38 (0x290-byte groups, 0x28-byte slots); scripts pick one of two list builders by it; the set 0x3CE4 enumerates is the one at +0x24; guessed"
}
```
