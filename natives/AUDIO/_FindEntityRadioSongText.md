---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _FIND_ENTITY_RADIO_SONG_TEXT

```c
// 0x2698153DBC2B0B9A
int _FIND_ENTITY_RADIO_SONG_TEXT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3A10",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity) -> hash: same path as 4561 but formats \"%dS\" (string at 0x146786aed), the song title label of the track the entity's radio plays; ARTIST < SONG matches address order"
}
```
