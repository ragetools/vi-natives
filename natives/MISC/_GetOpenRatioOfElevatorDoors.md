---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_OPEN_RATIO_OF_ELEVATOR_DOORS

```c
// 0x94EEF9AB986182A1
float _GET_OPEN_RATIO_OF_ELEVATOR_DOORS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C197C0",
 "calls": 95,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "143c1ee80: elevator instance +0x100 float; hotelwidowelevator waits for it > 0.2 after the open request, other scripts test <= 0.5 / <= -1.0 when _GET_ELEVATOR_STATE == 0x77D37405; OF_ELEVATOR vocabulary so it sorts after _GET_ELEVATOR_STATE"
}
```
