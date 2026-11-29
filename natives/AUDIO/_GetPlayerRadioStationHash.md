---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYER_RADIO_STATION_HASH

```c
// 0x0329D4DB2FC4C2D5
int _GET_PLAYER_RADIO_STATION_HASH();
```

## Return value

## Research
```json
{
 "rva": "0x04BF48C0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> hash: player vehicle audio (FUN_144fd4560) +0x1C0 emitter -> +0x360 current station -> name hash +8, 0 when none; sorts between GET_PLAYER_RADIO_STATION_GENRE and GET_PLAYER_RADIO_STATION_INDEX",
 "scripthook_vi_guess": "GET_PLAYER_RADIO_STATION_GENRE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
