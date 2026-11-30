---
ns: MISC
aliases: ["_SET_RESET_TIME_OF_COMPOUND"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SCHEDULED_RESET_TIME_OF_COMPOUND

```c
// 0xBA22CF0CD6185A91
void _SET_SCHEDULED_RESET_TIME_OF_COMPOUND(Hash compound, int time);
```

## Parameters
* **compound**:
* **time**:

## Research
```json
{
 "rva": "0x03C15E70",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "compound record int +0x1c = value (getter 142afb610 is 0x8B8A); scripts pass _GET_SECONDS_SINCE_BASE_YEAR or a future date with 0x83CD, and 0 when resetting with 0xBC21(c,0) | third blind reading agrees: _SET_RESET_TIME_OF_COMPOUND"
}
```
