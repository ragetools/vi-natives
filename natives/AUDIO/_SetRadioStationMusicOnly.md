---
ns: AUDIO
aliases: ["SET_RADIO_STATION_MUSIC_ONLY"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_RADIO_STATION_MUSIC_ONLY

```c
// 0xFD2745E884486216
void _SET_RADIO_STATION_MUSIC_ONLY(int radioStation, BOOL toggle);
```

## Parameters
* **radioStation**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BF92E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(station hash, bool): looks the station up with the radio-station resolver FREEZE_RADIO_STATION uses (1409c9040) and writes byte +0x652 (freeze flag is +0x650); GTA V signature (station, toggle) and the window fit | blind second reading: SET_RADIO_STATION_MUSIC_ONLY"
}
```
