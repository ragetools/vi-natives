---
ns: ENTITY
aliases: ["_SET_ENTITY_INTERACTION_ALLOWED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_INTERACTION_ENABLED

```c
// 0x7B6D151AC33AA2EA
void _SET_ENTITY_INTERACTION_ENABLED(Entity p0, int slot, BOOL toggle, BOOL p3);
```

## Parameters
* **p0**:
* **slot**:
* **toggle**:
* **p3**:

## Research
```json
{
 "rva": "0x03C13DF0",
 "calls": 1030,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Slot index <4 plus two bools on the carriable component, creating it if absent; 1000+ call sites, typically (ped,2,1,0) on player setup and (ent,0,1,0) as a switch. | third blind reading agrees: _SET_ENTITY_INTERACTION_ENABLED"
}
```
