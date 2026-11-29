---
ns: AUDIO
confidence: rage.tools estimate medium
---
## _IS_SCRIPTED_CONVERSION_ONGOING

```c
// 0xF5F5E1980FE3A8F1
BOOL _IS_SCRIPTED_CONVERSION_ONGOING(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6970",
 "calls": 1318,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_SCRIPTED_CONVERSION_ONGOING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among IS_PED_TRYING_TO_ENTER_A_LOCKED_VEHICLE < IS_RADIO_RETUNING < IS_SCRIPTED_CONVERSATION_CREATED < IS_SCRIPTED_CONVERSATION_LOADED < IS_SCRIPTED_CONVERSION_ONGOING < IS_SCRIPTED_CONVERSATION_PLAYING < IS_SCRIPTED_SPEECH_PLAYING < IS_VEHICLE_RADIO_ON < IS_TRANSPORT_SEAT_OCCUPIED; "
}
```
