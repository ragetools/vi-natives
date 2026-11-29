---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_MODE_NONE

```c
// 0xA4C7A256FEF781ED
BOOL _IS_PROTAGONIST_MODE_NONE();
```

## Return value

## Research
```json
{
 "rva": "0x045037F0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_NONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_144515690 = player manager +0x194 == 0 (the same test 0x7604 makes through another helper); scripts branch to state 2 on it; sorts after 0x2B97 (==1) and before 0xD91F and IS_SPECIAL_ABILITY_ACTIVE; value meaning guessed"
}
```
