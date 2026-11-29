---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _SET_WANTED_SUPPRESSED

```c
// 0xBD98CF676638B3A1
void _SET_WANTED_SUPPRESSED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91E30",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool): crime suppression byte DAT_14a1e8940 bit 7; readers 142dbf640 (creates or attaches the type-1 wanted incident for a crime) return 0 while it is set, and so does 1400ea470 (law-relevant ped test); sorts after _SET_WANTED_LEVEL_FOR_PED and before the season setters"
}
```
