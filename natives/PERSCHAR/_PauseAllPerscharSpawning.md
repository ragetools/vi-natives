---
ns: PERSCHAR
aliases: ["_PAUSE_PERSISTENT_CHARACTER_SPAWNING"]
confidence: rage.tools estimate low
---
## _PAUSE_ALL_PERSCHAR_SPAWNING

```c
// 0xF1F46645103A3998
void _PAUSE_ALL_PERSCHAR_SPAWNING();
```

## Research
```json
{
 "rva": "0x04BD2BA0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PAUSE_ALL_PERSCHAR_SPAWNING",
 "estimate_confidence": "low",
 "estimate_evidence": "No arguments: sets byte +0x10 of the perschar manager (DAT_14a9ec8e8, beside the perschar pool) to 1. One call in bankheistfinale before listing the perschars of an itemset and despawning them."
}
```
