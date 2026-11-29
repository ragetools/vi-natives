---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_MAP_STATE_REQUEST

```c
// 0xE52EA7D1124F58AF
void _REMOVE_MAP_STATE_REQUEST(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C1A3F0",
 "calls": 504,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "141120480 queues a predicate on (requester p0, flag p2) to 141fc2ca0, which removes matching entries from the key's request list and then works on the same swiss map DAT_14ab7eae8/DAT_14ab7eaf0 that 0xEB259A73699446F5 (142ad6270) fills; scripts call (3, 0x5BD8289D, 1) right before EB25(3, 0x5BD8289D, value, ...), i.e. withdraw then re-request; was \"_SET_SCRIPT_STATE_FLAG\" with the subsystem uniden"
}
```
