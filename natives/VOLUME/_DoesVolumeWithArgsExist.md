---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _DOES_VOLUME_WITH_ARGS_EXIST

```c
// 0x5E4F8A54789BD137
BOOL _DOES_VOLUME_WITH_ARGS_EXIST(Any* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A81200",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(&query, bool) -> bool: 141d5b2d0 turns a script struct {coords +0, entity +0x10 whose position wins, radius +0x20, flags +0x24, type array +0x28, hash +0x30} into the same volume query and runs 141a20fa0(DAT_14a4bbff8); scripts fill the radius from a tunable and types 0x3984B015, 0x50F0C64E, 0x26130251; sorts after DOES_VOLUME_EXIST; ARGS follows REQUEST_VOLUME_LOCK_WITH_ARGS"
}
```
