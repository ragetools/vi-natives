---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_CAN_BE_ENTERED_BY_PLAYER

```c
// 0x5A45C32091206DB5
void _SET_CAN_BE_ENTERED_BY_PLAYER(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C12990",
 "calls": 107,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, BOOL): for entity types 2-4 with the transport component, writes byte +0x1D9 of it; 108 sites toggle it on mission vehicles beside SET_TRANSPORT_CONFIG_FLAG and seat-preference calls. Must sort between SET_CAN_AUTO_VAULT_ON_ENTITY and SET_CAN_CLIMB_ON_ENTITY. | third blind reading agrees: _SET_CAN_BE_USED_BY_PLAYER"
}
```
