---
ns: MISC
aliases: ["_ADD_SCRIPT_AREA_TAG"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_SCRIPT_AREA_EVENT_TRIGGER

```c
// 0x8077C1877E7F2923
void _SET_SCRIPT_AREA_EVENT_TRIGGER(int area, Hash trigger);
```

## Parameters
* **area**:
* **trigger**:

## Research
```json
{
 "rva": "0x03C1A810",
 "calls": 2076,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143c1c990: finds or creates the area's 0x9c extension and adds the hash to its list; shares callees with _CLEAR_SCRIPT_AREA_EVENT_TRIGGER, which scripts call as its opposite (if on 8077(area, h) else CLEAR(area, h)); 0x02A5 tests it.",
 "estimate": "MISC::_ADD_SCRIPT_AREA_TAG",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: named by the blind readers as out of order; no bracket; 0x143c1c990: area=0x1413975d0(id), finds or creates component type 0x9c (vtable 0x146536ac0) and adds the hash to its list unless present; tag literals include 0x7748019A restrictedarea; _0x09E3FC0CC35714E5(area, tag) is the removal in the same scripts"
}
```
