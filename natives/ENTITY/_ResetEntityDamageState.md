---
ns: ENTITY
aliases: ["_RESET_ENTITY_DAMAGE"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_ENTITY_DAMAGE_STATE

```c
// 0x522F748218065DE1
void _RESET_ENTITY_DAMAGE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11D80",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(entity): ped -> 145049640 comp, other non-vehicle-type -> health comp; reads the current health (GetEntityHealth path) and re-evaluates the damage state 141a44990 from it. Scripts call it on vehicles while resetting them (hotwire off, engine off, leaks off). | blind second reading: _RESET_ENTITY_PHYSICS_STATE"
}
```
