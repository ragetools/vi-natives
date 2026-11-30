---
ns: MISC
aliases: ["_GET_TABLE_ENTRY_FROM_HASH"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_TEXT_MESSAGE_DATA

```c
// 0x85CF5CC01E0013D5
Any* _GET_TEXT_MESSAGE_DATA(Hash message, BOOL* found);
```

## Parameters
* **message**:
* **found**:

## Return value

## Research
```json
{
 "rva": "0x03CD34F0",
 "calls": 62,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "141027e20: SwissTable of 0x390-byte groups at 0x1492dfb80+0x20/+0x28, the text message data whose version and slot count the neighbours read; sets found, else default 0x1492dfe68; keys come from 0xB33E and 0x8368; 62 sites. | adjudicated (A)"
}
```
