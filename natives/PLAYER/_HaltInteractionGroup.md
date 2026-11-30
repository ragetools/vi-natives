---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _HALT_INTERACTION_GROUP

```c
// 0xEE180F2C60D99935
void _HALT_INTERACTION_GROUP(int interactionGroup);
```

## Parameters
* **interactionGroup**:

## Research
```json
{
 "rva": "0x04502580",
 "calls": 2253,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(interaction group) -> sets bit 1 of group flags +0x148; counterpart of 0x2BE0; 2253 sites. Verb invented, held by the clear < set order before HAS_*. | third blind reading agrees: _HALT_INTERACTION_GROUP"
}
```
