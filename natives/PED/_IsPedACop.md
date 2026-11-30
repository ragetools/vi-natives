---
ns: PED
aliases: ["_IS_PED_COMPONENT_FLAG_SET"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_PED_A_COP

```c
// 0xCC532654BF7AE433
BOOL _IS_PED_A_COP(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8C080",
 "calls": 32,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped ECS component 0x12 byte +0x3c bit 0; scripts test peds from itemsets with it beside player wanted level, IS_PED_DEAD_OR_DYING and law incidents; 'cop' is a guess from those uses | blind second reading: _IS_PED_COP"
}
```
