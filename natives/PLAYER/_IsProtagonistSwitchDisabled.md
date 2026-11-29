---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_SWITCH_DISABLED

```c
// 0xD91F18C8268DCF73
BOOL _IS_PROTAGONIST_SWITCH_DISABLED();
```

## Return value

## Research
```json
{
 "rva": "0x04503840",
 "calls": 29,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_SWITCH_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_144515670 returns manager DAT_14a94b7a8 byte +0x190 (+0x191 is read by 0x7FDE); scripts test it with 0xBFAB (if !D91F && !BFAB); the switch wording is the earlier estimate, not shown by the code; must sort after the +0x194 readers and before IS_SPECIAL_ABILITY_ACTIVE"
}
```
