---
ns: MISC
aliases: ["GET_FRIENDLY_FIRE_OPTION"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_HASH

```c
// 0x655434928AD8173A
Hash _GET_GLOBAL_SETTINGS_HASH();
```

## Return value

## Research
```json
{
 "rva": "0x044FF470",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144518350 returns +0x24 of the object at *DAT_149e25720 (the settings global whose stores the neighbouring array getters read), 0 if absent; script class returns it from a getter method"
}
```
