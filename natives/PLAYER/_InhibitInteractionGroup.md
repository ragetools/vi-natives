---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _INHIBIT_INTERACTION_GROUP

```c
// 0xE8BB5A4A12A329E1
void _INHIBIT_INTERACTION_GROUP(int interactionGroup);
```

## Parameters
* **interactionGroup**:

## Research
```json
{
 "rva": "0x04502980",
 "calls": 63,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction group) -> sets bit 4 (|0x10) of group flags +0x148; counterpart of 0xD3A9; scripts call it on teardown. Verb invented. | third blind reading agrees: _INHIBIT_INTERACTION_GROUP"
}
```
