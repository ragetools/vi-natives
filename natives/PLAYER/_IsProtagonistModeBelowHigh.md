---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_MODE_BELOW_HIGH

```c
// 0xBFAB5EA7388E1A98
BOOL _IS_PROTAGONIST_MODE_BELOW_HIGH();
```

## Return value

## Research
```json
{
 "rva": "0x045035C0",
 "calls": 14,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_BELOW_HIGH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_144515730 = player manager DAT_14a94b7a8 +0x194 < 2; +0x194 is the 0..3 value _GET_PROTAGONIST_MODE (0x1042) reduces to 0/1/2 and scripts map to dialogue values Low/medium/High; first of the +0x194 readers BFAB < 4007 < 618C < (7FDE +0x191) < 7604 < 0250 < (2B97 ==1) < (A4C7 ==0) < D91F"
}
```
