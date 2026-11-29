---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _SKIP_RADIO_STATION_FORWARD

```c
// 0x26B0B99597630CA0
BOOL _SKIP_RADIO_STATION_FORWARD(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF9850",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(station hash, seconds) -> bool: 14243d2d0 adds the seconds to station+0x3a8 (double) unless frozen (+0x650) and returns not-frozen; scripts pass GET_RADIO_STATION_NAME(i) and 3600.0; sorts SKIP_RADIO_FORWARD < x < SKIP_TO_NEXT_SCRIPTED_CONVERSATION_LINE"
}
```
