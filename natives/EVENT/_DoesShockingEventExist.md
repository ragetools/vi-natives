---
ns: EVENT
confidence: rage.tools exe-behaviour
---
## _DOES_SHOCKING_EVENT_EXIST

```c
// 0xAC2DB18EE255D205
BOOL _DOES_SHOCKING_EVENT_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C07870",
 "calls": 50,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(id) -> 143c34e50 walks the event list DAT_14a951458 (+0x24c index, +0x28c count) for an entry with flag 2 and id +0x10c; scripts call it before REMOVE_SHOCKING_EVENT(id) on ids from ADD_SHOCKING_EVENT_FOR_ENTITY. Between DOES_PARTICLE_FX_LOOPED_EXIST and DOES_THREAD_*"
}
```
