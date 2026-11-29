---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TRIGGER_ROBBERY_ITEM_EVENT

```c
// 0x1FC70F329BB6F5B9
void _TRIGGER_ROBBERY_ITEM_EVENT(unsigned int p0, int p1, int p2, Entity p3, unsigned int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x0446A780",
 "calls": 71,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "14446aac0: site by hash in DAT_14ab76980 then 142dfddf0(site item, kind, index, ped, event hash); 6 cells = (site, kind, index, ped, event); same family as DE5C"
}
```
