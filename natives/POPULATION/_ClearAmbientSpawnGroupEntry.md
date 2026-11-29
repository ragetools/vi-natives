---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_AMBIENT_SPAWN_GROUP_ENTRY

```c
// 0x9873BFAF9451F639
void _CLEAR_AMBIENT_SPAWN_GROUP_ENTRY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044FD8C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(group, item, entry) -> FUN_14451b600: DAT_14a951d08[group] (count DAT_14a951d10) item list, FUN_141ff98b0(item+8, entry, 1, 1): if the 0x1C-byte entry is occupied (+0x18) releases its entity (+4, FUN_1409ea7e0) and resets it; robbergetvehicle calls it after 0xD4FA(group,item) on the entry 0xA329 found; noun from the wave-3 family (0xD4FA / 0x8C2C _CLEAR_AMBIENT_SPAWN_GROUP_ITEM / _GROUP)"
}
```
