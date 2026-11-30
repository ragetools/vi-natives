---
ns: SCRIPT
aliases: ["_WORLD_STATE_IS_REQUESTED_BY_SCRIPT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _WORLD_STATE_IS_ACTIVE

```c
// 0x421665A2B8669A5F
BOOL _WORLD_STATE_IS_ACTIVE(Hash group, Hash state);
```

## Parameters
* **group**:
* **state**:

## Return value

## Research
```json
{
 "rva": "0x03CD9F00",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Checked as !f(a,b) && !79E9(a,b) before setting a state; shares callees with _WORLD_STATE_IS_VALID. Returns bool. | third blind reading agrees: _WORLD_STATE_IS_STATE_ACTIVE"
}
```
