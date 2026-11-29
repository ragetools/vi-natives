---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _WRITE_TERRITORY_EVENT_TIME

```c
// 0x8BB3AB79D08FB71F
void _WRITE_TERRITORY_EVENT_TIME(int p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C186C0",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(int, hash, hash, int) -> 142afb3f0: finds or appends the 16-byte record (a,b,c) in DAT_147bd1c60 (count 0x147bd1c5c, capacity 0x147bd1c58) and stores the 4th value at +0xc: the writer of the table 0xE96C16314B175F9B reads (first pass _READ_TERRITORY_EVENT_TIME, at 3c10160 just before REGISTER_); scripts pass GET_GAME_TIMER; at 3c186c0 right after WOULD_ENTITY_BE_OCCLUDED, so WRITE_ continues that"
}
```
