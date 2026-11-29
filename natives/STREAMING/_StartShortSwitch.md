---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _START_SHORT_SWITCH

```c
// 0xA88707D5ED8AB5BA
void _START_SHORT_SWITCH(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04463300",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(&{from ped, to ped, int}): both CPed, refused while switching, 14265ad80 sets switch state 3; the script calls SET_PLAYER_SHORT_SWITCH_STYLE just before; bracket START_SHAPE_TEST_SWEPT_SPHERE..STAT_ excludes START_PLAYER_SHORT_SWITCH"
}
```
