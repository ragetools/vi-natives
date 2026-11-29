---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _TRY_START_COOLDOWN

```c
// 0xF99B968CFED35C94
BOOL _TRY_START_COOLDOWN(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A96A20",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(hash, duration ms) -> bool: FUN_144a98f80: now = FUN_1405f2ef0; if the hash is in map DAT_14a922ed0/ed8 and its time is not past (FUN_144e3f230) returns false, else stores now+duration (FUN_142b26aa0) and returns true; durations 60000, 600000, 300000; the reader of the same map is 0xF26B; bracket after 0x0D46, before 0x658E"
}
```
