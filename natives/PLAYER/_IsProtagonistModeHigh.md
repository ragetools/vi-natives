---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_MODE_HIGH

```c
// 0x618C23260BB535A9
BOOL _IS_PROTAGONIST_MODE_HIGH();
```

## Return value

## Research
```json
{
 "rva": "0x04503660",
 "calls": 23,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_HIGH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_144515710 = manager +0x194 > 1 (same as 0x4007); scripts set dialogue variable 0x2483FA5D to \"High\" when true and \"Low\" otherwise, the values _GET_PROTAGONIST_MODE's switch assigns to 2+/0"
}
```
