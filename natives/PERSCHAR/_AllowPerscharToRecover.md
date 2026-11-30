---
ns: PERSCHAR
aliases: ["_ALLOW_PERSCHAR_TO_DESPAWN"]
confidence: rage.tools estimate low
---
## _ALLOW_PERSCHAR_TO_RECOVER

```c
// 0x21705E64B07E152E
void _ALLOW_PERSCHAR_TO_RECOVER(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC6840",
 "calls": 308,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ALLOW_PERSCHAR_TO_RECOVER",
 "estimate_confidence": "low",
 "estimate_evidence": "perschar node -> shared _REVIVE_PERSCHAR helper with 1 sets +0x1A0 = 0 and clears +0x1A1 over the node tree; scripts call it after _ENABLE_PERSISTENT_CHARACTER and before _RELEASE_PERSCHAR_OWNERSHIP"
}
```
