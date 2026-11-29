---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEATHER_TYPE_CYCLE_ENTRY

```c
// 0x3F3ACBCC0677FAF4
int _GET_WEATHER_TYPE_CYCLE_ENTRY();
```

## Return value

## Research
```json
{
 "rva": "0x03E888E0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> hash: 142370910 reads the current weather cycle (array 0x14ab46538 stride 0x18, index 0x14ab46548) entry 0x14ab4654c (stride 40) first dword; 0xA8DEA12430B4DBDA (next handler) returns the cycle's own hash (+0); saved with _GET_NEXT_WEATHER_TYPE_HASH_NAME and frozen flag by arcade/save scripts"
}
```
