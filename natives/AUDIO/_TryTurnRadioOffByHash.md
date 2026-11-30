---
ns: AUDIO
aliases: ["_TRY_START_AUDIO_EVENT_BY_HASH"]
confidence: rage.tools estimate low
---
## _TRY_TURN_RADIO_OFF_BY_HASH

```c
// 0xAAF5D19F69153025
BOOL _TRY_TURN_RADIO_OFF_BY_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BFA490",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_TRY_TURN_RADIO_OFF_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "hash -> bool: finds an object by hash in manager DAT_14764e3a0[0] and sends it a category-8 message of kind 2 (the kind E762/40AA/CCF4 send to switch a radio off); AAC8 is the same with kind 1; clublaunchparty calls each in opposite branches"
}
```
