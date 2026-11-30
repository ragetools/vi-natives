---
ns: SCRIPT
aliases: ["_COLLECT_WATCHED_SCRIPT_ITEMS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_NUMBER_OF_EVENTS

```c
// 0x4566E7F729CA9638
int _GET_NUMBER_OF_EVENTS(int eventGroup);
```

## Parameters
* **eventGroup**:

## Return value

## Research
```json
{
 "rva": "0x029CC170",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Group 0..8: gathers that group's events (pools also built by GET_EVENT_DATA's init) into the thread's list (+0x550, count +0x54c) and returns the count; matches GTA V GET_NUMBER_OF_EVENTS(int). shared.cs calls it per group before reading the list with 0x5C58. | adjudicated (new)"
}
```
