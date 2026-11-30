---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_CONTENT_LOCATION_DEFAULT_STATE

```c
// 0x33F3AD9A608AC56E
void _SET_CONTENT_LOCATION_DEFAULT_STATE(Hash location, int state);
```

## Parameters
* **location**:
* **state**:

## Research
```json
{
 "rva": "0x03CD6A60",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Finds content-location record in 0x149e25070 and stores the byte at +0x14; scripts pass 7 or 8 chosen by player character, or a value from a state struct. | third blind reading agrees: _SET_CONTENT_LOCATION_STATE"
}
```
