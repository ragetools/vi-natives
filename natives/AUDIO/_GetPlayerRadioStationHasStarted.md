---
ns: AUDIO
aliases: ["_GET_PLAYER_RADIO_STATION_HAS_CHANGED"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_PLAYER_RADIO_STATION_HAS_STARTED

```c
// 0x53342055DCF38688
BOOL _GET_PLAYER_RADIO_STATION_HAS_STARTED(BOOL ignorePlaying);
```

## Parameters
* **ignorePlaying**:

## Return value

## Research
```json
{
 "rva": "0x04BF4860",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Player vehicle audio (144fd4560) byte +0x3D7, or also vfunc +0x68 when the argument is false: the player twin of 2D6C's radio-on test; sorts between GET_PLAYER_RADIO_STATION_GENRE and _GET_PLAYER_RADIO_STATION_HASH | blind second reading: _GET_PLAYER_RADIO_STATION_HAS_PLAYBACK"
}
```
