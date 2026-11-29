---
ns: MISC
aliases: ["VI_CRASH_NOW_INT"]
confidence: rage.tools exe-behaviour-medium
---
## _CRASH_NOW

```c
// 0x8FF02DDB3D89C6BE
void _CRASH_NOW(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCFB90",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(int code): FUN_143ce9a00 logs \"CrashNow: %d\" then executes int3; scripts call it right after 0xCF25848518D1DCB4(GET_HASH_OF_THIS_SCRIPT_NAME()) (0xCF25 is shipped as PRINTINT, which cannot sort there); bracket COUNT_PEDS_IN_COMBAT_WITH_TARGET..CREATE_CAMERA",
 "scripthook_vi_guess": "VI_CRASH_NOW_INT",
 "scripthook_vi_confidence": "verified-deny"
}
```
