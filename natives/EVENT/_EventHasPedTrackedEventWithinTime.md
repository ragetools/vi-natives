---
ns: EVENT
confidence: rage.tools exe-behaviour-medium
---
## _EVENT_HAS_PED_TRACKED_EVENT_WITHIN_TIME

```c
// 0x220A0FCDC8825C4C
BOOL _EVENT_HAS_PED_TRACKED_EVENT_WITHIN_TIME(Entity p0, int p1, float p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C085F0",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(ped, event type, float window, int) -> bool: 143c32a40: type != 0 and tracker +0xc08 of component 144fdf400 present, 14271a260(tracker, type, p4) gives the event time, true while game time DAT_14abbef40 < time + window; worldevents passes types 489/363/548/197 with 1000.0; bracket _EVENT_GET_TIME_SINCE_EVENT.._EVENT_RESET_PED_RESPONSES"
}
```
