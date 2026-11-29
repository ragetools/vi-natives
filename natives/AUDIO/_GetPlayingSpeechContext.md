---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYING_SPEECH_CONTEXT

```c
// 0x56C92433B5671DD7
unsigned int _GET_PLAYING_SPEECH_CONTEXT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4970",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144c07e40: ped speech component (145009180) current speech (1451dc3c0) +0x1c8 -> +0xa3c partial joaat finished in place (x*9, ^>>11, +<<15) -> context hash; compared with literal hashes after IS_AMBIENT_SPEECH_PLAYING; sorts between GET_PLAYER_RADIO_STATION_INDEX and GET_RADIO_STATION_NAME"
}
```
