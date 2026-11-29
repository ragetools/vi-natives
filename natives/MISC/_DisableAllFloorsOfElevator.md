---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _DISABLE_ALL_FLOORS_OF_ELEVATOR

```c
// 0x970900E5BAE85721
void _DISABLE_ALL_FLOORS_OF_ELEVATOR(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C18C70",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(elevator) -> 143c20c60: elevator 141979c80, floor bitset +0x80 (words +0x88, bits +0x8c) cleared then inverted (141d2c900) = all bits set; siblings 0x9742 sets one bit, 0x4DF0 clears all, 0x9124 clears one; scripts set bits 0..8 and clear 9 to leave one floor; DISABLE_ALL < DISABLE_FLOOR < .. < ENABLE_ALL < ENABLE_FLOOR matches the address order inside DETACH_SCRIPT_AREA..FIND_ELEVATOR"
}
```
