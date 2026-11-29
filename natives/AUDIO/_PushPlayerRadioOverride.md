---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PUSH_PLAYER_RADIO_OVERRIDE

```c
// 0x9204CFC4E4C4BC4B
BOOL _PUSH_PLAYER_RADIO_OVERRIDE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF74B0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_PUSH_PLAYER_RADIO_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (settings struct) -> bool: radio emitter of the local player (140643e00(DAT_14ab5cdf8+4000/+0xfa8, DAT_14ab56e38)) -> 1414e4fc0(emitter, settings); scripts set f_14 to RADIO_GENRE_CLASSIC_ROCK / radio_genre_latin_modern_pop after GET_PLAYER_RADIO_STATION_GENRE; sorts after 0x334F"
}
```
