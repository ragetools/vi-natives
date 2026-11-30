---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_INTERACTION_STYLE

```c
// 0x945ACBE05BE60650
void _SET_ENTITY_INTERACTION_STYLE(Entity p0, Hash style);
```

## Parameters
* **p0**:
* **style**:

## Research
```json
{
 "rva": "0x03C141F0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Dynamic entity: component 0x22 (queued add when missing) record +0x8a0 gets a hash; scripts pass Hash(\"blip_style_objective\"), 0xAFAD93F0, 0x53EFEE6E beside the interaction state/flags setters. | blind second reading: _SET_ENTITY_INTERACTION_STYLE"
}
```
