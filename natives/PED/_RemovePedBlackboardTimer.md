---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_PED_BLACKBOARD_TIMER

```c
// 0x8AC5E6383DD0BCAC
void _REMOVE_PED_BLACKBOARD_TIMER(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4390",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, hash) -> 144be5750: component 0xC (144e6ea40) 140f5dd90(comp, 2, hash) removes the 12-byte keyed entry from list +0x4304/+0x4308; shared.cs: if 0x4DDF(ped,h) (blackboard float x1000 = ms) is 0 call 0xA65D(ped,h,5000+n,1) (adds to the same list via 14399f190), when it reaches n call this; the three sit right after the BLACKBOARD_INT get/set/remove handlers, so a fifth blackboard kind sorting "
}
```
