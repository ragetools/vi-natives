---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_SCRIPTED_CONVERSATION_LOADED_LINE_COUNT

```c
// 0x51CEE2CDCBA34CD2
int _GET_SCRIPTED_CONVERSATION_LOADED_LINE_COUNT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4B70",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_SCRIPTED_CONVERSATION_LOADED_LINE_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c07ce0: conversation record (142aa6c00 on DAT_14ab739c0) +0x108 data -> word +0x28 (-1 no conversation, 0 not loaded); 0x26235DCA888C4321 compares current line +0x1e4 with data+0x28 minus data+0x56; scripts store it per conversation and clear history when a count reaches it. True lower bound is GET_RADIO_STATION_NAME: GET_CURRENT_SCRIPTED_CONVERSATION_LINE at 0x4bf4ab0 sorts out"
}
```
