---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_PERSCHAR_POOL

```c
// 0x26786801348803FD
void _RESET_PERSCHAR_POOL();
```

## Research
```json
{
 "rva": "0x04BD5320",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> 142859320: walks perschar pools DAT_14a9ec8f0/1478b0dd0 and resets every live entry whose record +0x112 == 1 (142857bc0); shared calls it before re-reading player_jason/player_lucia | third blind reading agrees: _RESET_PERSCHAR_POOL"
}
```
