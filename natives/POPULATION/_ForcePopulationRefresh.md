---
ns: POPULATION
confidence: rage.tools exe-ghidra-consensus-3
---
## _FORCE_POPULATION_REFRESH

```c
// 0x8E7C399BC0AADA18
void _FORCE_POPULATION_REFRESH(int flags);
```

## Parameters
* **flags**:

## Research
```json
{
 "rva": "0x04A817F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "141db7310 with {flags & 3, no coordinates}, the same request as 0x8935; minigolf and motelmudclub call it with 0 right before INSTANTLY_FILL_PED_POPULATION and INSTANTLY_FILL_VEHICLE_POPULATION. | third blind reading agrees: _FORCE_POPULATION_REFRESH"
}
```
