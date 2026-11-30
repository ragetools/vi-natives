---
ns: SCRIPT
aliases: ["_SET_COMBAT_TUNING_PRESET"]
confidence: rage.tools estimate low
---
## _SET_MODIFIER_PRESET_FOR_SCRIPT

```c
// 0xBC6E96708F707FD3
void _SET_MODIFIER_PRESET_FOR_SCRIPT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506D90",
 "calls": 75,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_MODIFIER_PRESET_FOR_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> FUN_1445121a0: keeps one {script thread, hash} entry per script in DAT_149e256f0 +0xa8..+0xb0 if the hash is in a sorted 48-byte preset table, 0 removes it; missions set a hash at start and 0 at cleanup; 75 calls"
}
```
