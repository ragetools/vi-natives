---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _IS_SWITCH_PARTNER_ACTIVE

```c
// 0x11826210DD9800F0
BOOL _IS_SWITCH_PARTNER_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04503D50",
 "calls": 745,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: FUN_1443efc20 returns the byte at player manager DAT_14a94b7a8+0x13c, set by 0x9A6A856B (1 after the partner is set up, 0 together with 0xABFD1F42(0)); scripts guard every use of 0xDA47D31E (partner ped) with it; sorts after IS_SPECIAL_ABILITY_ENABLED, so not IS_PARTNER_*"
}
```
