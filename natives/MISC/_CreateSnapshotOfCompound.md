---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_SNAPSHOT_OF_COMPOUND

```c
// 0xA95AF82C238B2A71
BOOL _CREATE_SNAPSHOT_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C06D00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(compound hash, key) -> bool: thunk 142afab60 returns false if (compound,key) is already in the 0x50-byte list DAT_147bd1c70/1c6c (142afacf0), else copies the record's counters +8..+0x18, +0x34 and slots +0x38/+0x48 into a new entry; 79A0 deletes the same entry; sorts after _CREATE_SHOCKING_EVENT and before CDE1"
}
```
