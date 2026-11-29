---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_IS_USING_ANY_ACTION_IN_MASK

```c
// 0xAD3F87AD7F34AACB
BOOL _GET_LOCAL_PLAYER_IS_USING_ANY_ACTION_IN_MASK(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFD80",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_IS_USING_ANY_ACTION_IN_MASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mask) -> bool: FUN_144517ad0 tests six hashes (bits 1..0x20: 0xF556F2B6, 0xEF0C005C, 0xA0A304FE, 0x18476421, 0x86E1231D, 0xD225EBF6) in the library set +0xBF4/+0xBF8 (FUN_140bc3240); one call passes 63 (all); hashes unresolved"
}
```
