---
ns: AUDIO
aliases: ["_WAS_PED_SPEECH_CONTEXT_IN_SLOT"]
confidence: rage.tools estimate low
---
## _DOES_PED_AUDIO_SLOT_CONTAIN_HASH

```c
// 0x7BC29BDDF6231CC4
BOOL _DOES_PED_AUDIO_SLOT_CONTAIN_HASH(Ped p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BFAB20",
 "calls": 30,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "AUDIO::_DOES_PED_AUDIO_SLOT_CONTAIN_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> audio component via the FREEZE_MICROPHONE helper (+0x9c); slot < 4 (stride 0x570) list +0x4a0/+0x4a8 scanned for an item whose +0x10 equals the hash; scripts test PLAYER_PED_ID with 0x20D0D3F5 slot 0 before starting a GPS route."
}
```
