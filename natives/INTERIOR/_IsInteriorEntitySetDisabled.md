---
ns: INTERIOR
aliases: ["_IS_INTERIOR_ENTITY_SET_SUPPRESSED"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_INTERIOR_ENTITY_SET_DISABLED

```c
// 0xAB6E5C88EE520CAC
BOOL _IS_INTERIOR_ENTITY_SET_DISABLED(int interior, Hash entitySetName);
```

## Parameters
* **interior**:
* **entitySetName**:

## Return value

## Research
```json
{
 "rva": "0x03E93570",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Interior pool record, hash set at +0x128/+0x130 (not the active list); moneykidnap expects it true after DISABLE_INTERIOR/DEACTIVATE_INTERIOR_ENTITY_SET of that set; gamemodes re-enables the set when it returns true. | blind second reading: _IS_INTERIOR_ENTITY_SET_DISABLED"
}
```
