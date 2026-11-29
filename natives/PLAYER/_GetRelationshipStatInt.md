---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_RELATIONSHIP_STAT_INT

```c
// 0x3BD829C2732F126A
int _GET_RELATIONSHIP_STAT_INT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045017B0",
 "calls": 54,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "key hash -> int: relationship config DAT_14a94b7a8+0x140 map +0x88/+0x90 gives a stat index, read from the \"Relationship\" (0xAB1347A3) stat group via FUN_141dbe9c0/thunk_FUN_140309840; keys 0x2948DE57, 0x8D39A637, 0xF1ACEF1C (the last is 0x7242's level threshold) feed 0xE511D254B392363D; GET_TIME_SINCE_LAST_DEATH after it is doubtful (40 natives would have to fit before GET_TIME_SINCE_PLAYER_*)"
}
```
