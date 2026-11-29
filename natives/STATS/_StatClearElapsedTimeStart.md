---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _STAT_CLEAR_ELAPSED_TIME_START

```c
// 0xED60569A15B2AFAD
void _STAT_CLEAR_ELAPSED_TIME_START();
```

## Research
```json
{
 "rva": "0x044634E0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> 14447d170 zeroes DAT_149dd7cf8, the baseline 0x023176B4 stores and the listener of message 0xe5 (0x6A74796B, listener 1433173f0 registered by FUN_1457388a0) subtracts; time word from the 64-bit stat getter (see 0xA2198AE3); sorts after _STAT_CHARACTER_CONDITION_EVENT (0x4463490, wave 3)"
}
```
