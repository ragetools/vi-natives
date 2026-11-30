---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _GRANT_INTERACTION_GROUP

```c
// 0x2BE0C75F0255927C
void _GRANT_INTERACTION_GROUP(int interactionGroup);
```

## Parameters
* **interactionGroup**:

## Research
```json
{
 "rva": "0x045024E0",
 "calls": 744,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction group) -> clears bit 1 of group flags +0x148 (resolver shared with _IS_INTERACTION_GROUP_VALID); inverse of 0xEE18; order clear-group < clear-child < set-group < set-child. Verb invented. | third blind reading agrees: _GRANT_INTERACTION_GROUP"
}
```
