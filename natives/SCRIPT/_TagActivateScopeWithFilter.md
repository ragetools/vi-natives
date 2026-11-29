---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_ACTIVATE_SCOPE_WITH_FILTER

```c
// 0xF65641B2394B19A1
void _TAG_ACTIVATE_SCOPE_WITH_FILTER(int p0, int p1, Any p2, Any p3, Any p4, Any p5);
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
 "rva": "0x04465B40",
 "calls": 1503,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "141cbf390 builds a std::function filter (144478460, two hash arrays from arg2) and calls 141b9cc40, the core of 0x75549F1970AC6ACD: the scope is appended to the script record's active list (+0x10, count +0xc) unless 1429eebb0 finds it there, then 142a19690 applies the 7-byte per-type flags; that list is the one shipped _TAG_DEACTIVATE_SCOPE removes from; sorts before _TAG_ACTIVATE_SCOPE because _ "
}
```
