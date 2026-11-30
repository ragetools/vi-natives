---
ns: MISC
aliases: ["_REGISTER_TAGGED_AREA_ALLOWANCE_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REGISTER_SCRIPT_AREA_EVENT_TRIGGER_FOR_ENTITY

```c
// 0x73AF5F856B551240
void _REGISTER_SCRIPT_AREA_EVENT_TRIGGER_FOR_ENTITY(int script_hash, Entity p1, float unused, int area_hash, float enter_value, float exit_value, float extra);
```

## Parameters
* **script_hash**:
* **p1**:
* **unused**:
* **area_hash**:
* **enter_value**:
* **exit_value**:
* **extra**:

## Research
```json
{
 "rva": "0x03C1A2C0",
 "calls": 637,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "Same shape as the by-hash variant but takes a 2-cell entity (PLAYER_PED_ID) as the subject; resolves it via ResolveEntityRef. 637 sites. | third blind reading agrees: _REGISTER_SCRIPT_AREA_EVENT_FOR_ENTITY"
}
```
