---
ns: EVENT
confidence: rage.tools exe-ghidra-consensus
---
## _SET_SHOCKING_EVENT_RANGE_MULTIPLIER

```c
// 0xE2BC8358B4D4E576
void _SET_SHOCKING_EVENT_RANGE_MULTIPLIER(float multiplier);
```

## Parameters
* **multiplier**:

## Research
```json
{
 "rva": "0x03C160D0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "stores a global float (default 1.0) read by a virtual of ~100 event vtables that scales a max(range) value; reset with the event globals | blind second reading: _SET_SCRIPTED_SHOCKING_EVENT_RANGE"
}
```
