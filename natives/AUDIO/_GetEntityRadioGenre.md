---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _GET_ENTITY_RADIO_GENRE

```c
// 0x4566140E698983A5
int _GET_ENTITY_RADIO_GENRE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3F90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity) -> hash: radio emitter or vehicle audio +0x1C0 station -> genre (FUN_140c04e60 / FUN_14245c070, else +0x380 -> +8), default 0x52286504 = joaat(\"RADIO_GENRE_UNSPECIFIED\"); sorts after _GET_DRIVER_SEAT_INDEX and before _GET_ENTITY_RADIO_STATION; GET_PLAYER_RADIO_STATION_GENRE gives the vocabulary"
}
```
