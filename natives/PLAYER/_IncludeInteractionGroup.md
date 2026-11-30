---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _INCLUDE_INTERACTION_GROUP

```c
// 0xD3A9B7AF2AB611C6
void _INCLUDE_INTERACTION_GROUP(int interactionGroup);
```

## Parameters
* **interactionGroup**:

## Research
```json
{
 "rva": "0x045028E0",
 "calls": 45,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction group) -> clears bit 4 (&0xEF) of group flags +0x148; 0xE8BB sets it; order clear-group < clear-child (0x9D69) < set-group < set-child (0x5960). Verb invented. | third blind reading agrees: _INCLUDE_INTERACTION_GROUP"
}
```
