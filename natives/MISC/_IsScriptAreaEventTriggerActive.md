---
ns: MISC
aliases: ["_IS_PLAYER_IN_SCRIPT_AREA_EVENT_TRIGGER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_SCRIPT_AREA_EVENT_TRIGGER_ACTIVE

```c
// 0x02A538AE86A73FC5
BOOL _IS_SCRIPT_AREA_EVENT_TRIGGER_ACTIVE(int area, Hash trigger_hash);
```

## Parameters
* **area**:
* **trigger_hash**:

## Return value

## Research
```json
{
 "rva": "0x03C19F80",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Called right after a set-up native with the same (area, hash) pair and negated as a guard; pairs with CLEAR_SCRIPT_AREA_EVENT_TRIGGER usage. | third blind reading agrees: _IS_PLAYER_IN_SCRIPT_AREA_EVENT_TRIGGER"
}
```
