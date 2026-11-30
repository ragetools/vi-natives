---
ns: ENTITY
aliases: ["_OVERRIDE_ENTITY_INTERACTION_TYPE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _OVERRIDE_ENTITY_LOOT_TYPE

```c
// 0x977B4F1DC245AD87
void _OVERRIDE_ENTITY_LOOT_TYPE(Entity p0, Hash type);
```

## Parameters
* **p0**:
* **type**:

## Research
```json
{
 "rva": "0x03C0F910",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "validates the hash with 1417896e0 (also used by CREATE_PICKUP), writes it to the entity loot component +0xaf4 or queues component 0x21 carrying it; scripts pass 0xF60FE8B1 beside _SET_LOOT_CASH_AMOUNT/loot table overrides, 0 clears | third blind reading agrees: _OVERRIDE_ENTITY_PICKUP_TYPE"
}
```
