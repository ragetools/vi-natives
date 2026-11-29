---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _ENABLE_FLOOR_OF_ELEVATOR

```c
// 0x912443527F91A3A9
void _ENABLE_FLOOR_OF_ELEVATOR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C18E00",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(elevator, floor) -> 143c20b50 clears bit floor of the elevator bitset +0x80 (0x9742 sets it); billionairepregnant disables floors 0..8 with 0x9742 and then calls this for 9; a robbery script enables floor 1 after _FIND_ELEVATOR_AT_COORDS; set bit = floor unavailable is inferred from that pattern"
}
```
