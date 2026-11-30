---
ns: AUDIO
aliases: ["_IS_SCRIPTED_CONVERSION_ONGOING"]
confidence: rage.tools exe-ghidra-medium-official
---
## IS_SCRIPTED_CONVERSATION_ONGOING

```c
// 0xF5F5E1980FE3A8F1
BOOL IS_SCRIPTED_CONVERSATION_ONGOING(int conversation);
```

## Parameters
* **conversation**:

## Return value

## Research
```json
{
 "rva": "0x04BF6970",
 "calls": 1318,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144c06360: conversation lookup, flag +0x218 bit 4 and state +0x19c == 7; sole official name in the window LOADED<x<PLAYING; 1318 script calls gating restart/pause of conversations (GTA V version takes no arg)",
 "estimate": "AUDIO::_IS_SCRIPTED_CONVERSION_ONGOING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among IS_PED_TRYING_TO_ENTER_A_LOCKED_VEHICLE < IS_RADIO_RETUNING < IS_SCRIPTED_CONVERSATION_CREATED < IS_SCRIPTED_CONVERSATION_LOADED < IS_SCRIPTED_CONVERSION_ONGOING < IS_SCRIPTED_CONVERSATION_PLAYING < IS_SCRIPTED_SPEECH_PLAYING < IS_VEHICLE_RADIO_ON < IS_TRANSPORT_SEAT_OCCUPIED; "
}
```
