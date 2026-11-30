---
ns: STATS
confidence: rage.tools exe-ghidra-consensus
---
## _STAT_ADD_AREA_EVENT

```c
// 0x096670BC462BAF50
void _STAT_ADD_AREA_EVENT(int value);
```

## Parameters
* **value**:

## Research
```json
{
 "rva": "0x04463350",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Posts a one-int message from stats pool 0x148568a78 (1433335f0); called with a value from the script area just created by _CREATE_SCRIPT_AREA; wording guessed | blind second reading: _STAT_ADD_SCRIPT_AREA_EVENT"
}
```
