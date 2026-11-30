---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_PED_MENTAL_STATE

```c
// 0x54D7E080B8E64ED9
void _RESET_PED_MENTAL_STATE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5060",
 "calls": 113,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> 144be43a0: component 0x15 +0x20 sets +0xb4 back to 6 (the state 0xD4284D0DB6C62766 sets 0..6) unless +0xb0 > 6, refreshes entries; 113 calls when releasing ally peds; noun follows the setter guess | blind second reading: _RESET_PED_PANIC_STATE"
}
```
