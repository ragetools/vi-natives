---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PAUSE_PERSISTENT_CHARACTER_SPAWNING

```c
// 0xF1F46645103A3998
void _PAUSE_PERSISTENT_CHARACTER_SPAWNING();
```

## Research
```json
{
 "rva": "0x04BD2BA0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PAUSE_PERSISTENT_CHARACTER_SPAWNING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_145ebd4d0(1): sets byte +0x10 of manager DAT_14a9ec8e8 (next to the perschar pool DAT_14a9ec8f0); 0xE0D39E36D16A8557 sets it to 0; one call before listing and despawning every perschar"
}
```
