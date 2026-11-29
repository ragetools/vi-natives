---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_MODE_ELEVATED

```c
// 0x40077D8A2516D4DC
BOOL _IS_PROTAGONIST_MODE_ELEVATED();
```

## Return value

## Research
```json
{
 "rva": "0x04503610",
 "calls": 33,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_ELEVATED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_144515710 = manager +0x194 > 1, the same helper 0x618C calls, so two natives share one test; scripts pick 0x2B64833D/0xC5C71B91 variants on it; order between 0xBFAB and 0x618C"
}
```
