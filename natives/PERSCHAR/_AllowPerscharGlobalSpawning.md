---
ns: PERSCHAR
aliases: ["_ALLOW_PERSCHAR_MANAGER_UPDATES"]
confidence: rage.tools estimate low
---
## _ALLOW_PERSCHAR_GLOBAL_SPAWNING

```c
// 0xE0D39E36D16A8557
void _ALLOW_PERSCHAR_GLOBAL_SPAWNING();
```

## Research
```json
{
 "rva": "0x04BC6760",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ALLOW_PERSCHAR_GLOBAL_SPAWNING",
 "estimate_confidence": "low",
 "estimate_evidence": "clears byte +0x10 of the singleton DAT_14a9ec8e8 that 0xF1F46645103A3998 sets; bankheistfinale calls it after a loop of 0x22C4 on perschar hashes"
}
```
