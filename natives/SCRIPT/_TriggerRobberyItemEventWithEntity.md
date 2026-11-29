---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TRIGGER_ROBBERY_ITEM_EVENT_WITH_ENTITY

```c
// 0xDE5C317E1F242342
void _TRIGGER_ROBBERY_ITEM_EVENT_WITH_ENTITY(unsigned int p0, int p1, int p2, Entity p3, Entity p4, unsigned int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x0446A6E0",
 "calls": 19,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "14446ab40: item = 1417ac740(site, kind, index), then item vfunc +0x108(entity, ped, event); scripts pass event 0x5900E392 = joaat \"unlocksafe\" for kind 1 (safe); sorts before its ped-only twin"
}
```
