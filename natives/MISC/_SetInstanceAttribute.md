---
ns: MISC
aliases: ["SET_HOTWIRE_STATE"]
confidence: rage.tools estimate low
---
## _SET_INSTANCE_ATTRIBUTE

```c
// 0x4234BF4A3F9303AB
void _SET_INSTANCE_ATTRIBUTE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8FD80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_ATTRIBUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "(handle, int) -> pool DAT_14a922ec8 record (index<<8|generation): +0x18 = value unless record state +0 is 2; gamemodes calls it then invokes its callback with event 3; same pool as 0x82C5/0xDC18 instance natives; noun guessed"
}
```
