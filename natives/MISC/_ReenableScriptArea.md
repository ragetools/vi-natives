---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _REENABLE_SCRIPT_AREA

```c
// 0x6C8431D01F4F5EDA
void _REENABLE_SCRIPT_AREA(int area);
```

## Parameters
* **area**:

## Research
```json
{
 "rva": "0x03C1A170",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143c1e040: removes the area id from the global set that 0xED7D adds to and marks the system dirty when the set empties; scripts call ED7D(area) or this depending on a bool. | third blind reading agrees: _REENABLE_SCRIPT_AREA"
}
```
