---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_ROBBERY_ITEM_TASK

```c
// 0x9666E63C9AF239FB
void _SET_PED_ROBBERY_ITEM_TASK(Ped p0, int site, int itemType, int index, Entity p4);
```

## Parameters
* **p0**:
* **site**:
* **itemType**:
* **index**:
* **p4**:

## Research
```json
{
 "rva": "0x0446A290",
 "calls": 2,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "ped + robbery item lookup 1417ac740(site,type,index) (shared with _TRIGGER_ROBBERY_ITEM_EVENT_WITH_ENTITY), item vf238 target stored in ped task component +0x4d0 slot 0x4a; scripts pass till site after _SET_FIXTURE_ROBBERY_INFO | third blind reading agrees: _SET_PED_ROBBERY_ITEM_TARGET"
}
```
