---
ns: ENTITY
aliases: ["_SET_ENTITY_INTERACTION_ADJUSTMENT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_INTERACTION_DETACH_MODE

```c
// 0x4D5D5F12195FFEEE
void _SET_ENTITY_INTERACTION_DETACH_MODE(Vehicle p0, int mode);
```

## Parameters
* **p0**:
* **mode**:

## Research
```json
{
 "rva": "0x03C13D90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Creates/sets an int on the carriable component after clearing a carry (shares helper with SET_ENTITY_FULLY_LOOTED); sole call passes a cargo vehicle and 2 near cargo compartment setup. | third blind reading agrees: _SET_ENTITY_INTERACTION_DISABLE_MODE"
}
```
