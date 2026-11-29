---
ns: EVENT
confidence: rage.tools exe-behaviour-medium
---
## _EVENT_FLUSH_PED_RESPONSE_EVENT_TRACKER

```c
// 0x727BF12A5A3630B2
void _EVENT_FLUSH_PED_RESPONSE_EVENT_TRACKER(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C083C0",
 "calls": 113,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "same bracket, directly after _EVENT_FLUSH_ALL_EVENT_TRACKERS; ped -> flushes only the +0xc08 tracker (thunk_FUN_14179ccb0), while FLUSH_ALL (FUN_143c32c90) flushes +0xbf0, +0xbf8, +0xc00 and +0xc08; +0xc08 is the tracker 210599/700B read"
}
```
