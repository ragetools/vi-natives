---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_CAR_ENTITY_OF_ELEVATOR

```c
// 0x4AA9A66CA9376574
Entity _GET_CAR_ENTITY_OF_ELEVATOR(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19510",
 "calls": 189,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "elevator name hash -> instance (141979c80) -> pool handle +0x90 -> entity (1402a6520), 2 return cells; hotelwidowelevator reads its coords, heading and forward vector; the elevator noun comes from 69E5's states and the types RequestElevatorActionData/OpenElevatorActionData; the game's elevator props are prop_am_elevator_car_*"
}
```
