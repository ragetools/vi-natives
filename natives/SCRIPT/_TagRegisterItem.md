---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_REGISTER_ITEM

```c
// 0xF57E4F527589A7B8
BOOL _TAG_REGISTER_ITEM(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467FE0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "same shape as TAG_REGISTER_PED/PROP/VEHICLE: 142a0ec10 calls the shared register 142a0e070 with record type 0xA22723E1 (ped 0x34D90761, prop 0x8DA61C38, vehicle 0xDD245B9C, weaponpickup 0x4BD3E199); entities come from getter 0x6F91CCCA2BDFBA5F (sorts in TAG_GET_HASHES..TAG_GET_LIST) next to itemset/carrying natives; type noun unresolved, ITEM is the guess that fits both brackets"
}
```
