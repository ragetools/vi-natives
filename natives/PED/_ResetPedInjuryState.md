---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_PED_INJURY_STATE

```c
// 0x82BB5D1CB8C31D00
void _RESET_PED_INJURY_STATE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4E30",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> 144be4440: component 0x15 +0x20 sets +0xb0=0 and +0xb4=6 (both limits that 0xFACA and 0xD428 set) and refreshes the 0x44-byte part entries; called after 0x2DBA and 0xB818 before SET_ENTITY_HEALTH(max) | blind second reading: _RESET_PED_HEALTH_STATE"
}
```
