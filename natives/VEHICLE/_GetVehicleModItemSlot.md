---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_MOD_ITEM_SLOT

```c
// 0xAC7E989CA0303B7A
int _GET_VEHICLE_MOD_ITEM_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86C40",
 "calls": 47,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "item key -> 143817bc0 looks it up in DAT_14ab83eb8 (the 0x59D1 table) and returns record+0x10 -> +0xc, -1 when absent; scripts pass the result as the slot together with the item (Method_2(slots, slot, item)) and switch on slot hashes"
}
```
